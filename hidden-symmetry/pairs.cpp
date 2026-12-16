// A graph-only test. Independent field arithmetic, with no projective orbit
// code. For each code compare the degree lists inside one open neighborhood and
// certify that every graph automorphism preserves the Hamming distances.
#ifdef NDEBUG
#error Keep assertions enabled
#endif
#include <bits/stdc++.h>
using namespace std;
constexpr int M = 4096;
using W = uint64_t;
using Vec = array<long long, M>;
using Hist = map<int, int>;

void transform(Vec &x) {
  for (int h = 1; h < M; h *= 2)
    for (int i = 0; i < M; i += 2 * h)
      for (int j = i; j < i + h; j++) {
        auto a = x[j], b = x[j + h];
        x[j] = a + b;
        x[j + h] = a - b;
      }
}
int prod(int a, int b) {
  int x = 0;
  for (int j = 0; j < 3; j++)
    if (b >> j & 1)
      x ^= a << j;
  for (int j = 4; j >= 3; j--)
    if (x >> j & 1)
      x ^= 11 << (j - 3);
  return x;
}
void run(int n, int k, int d) {
  ifstream f("G" + to_string(n) + ".txt");
  vector<string> A(4);
  for (auto &s : A) {
    f >> s;
    assert(int(s.size()) == n);
  }
  W nz[M] = {};
  for (int x = 0; x < M; x++)
    for (int j = 0; j < n; j++) {
      int a = 0;
      for (int i = 0; i < 4; i++)
        a ^= prod((x >> (3 * i)) & 7, A[i][j] - '0');
      if (a)
        nz[x] |= W(1) << j;
    }
  // Mark all seven nonzero multiples of each column, using Walsh indices.
  // At a binary basis vector, character x -> (-1)^Tr(u.x) determines one bit.
  W mark[M] = {};
  for (int j = 0; j < n; j++)
    for (int a = 1; a <= 7; a++) {
      int freq = 0;
      for (int r = 0; r < 4; r++)
        for (int bit = 0; bit < 3; bit++) {
          int z = prod(prod(a, A[r][j] - '0'), 1 << bit);
          int zz = prod(z, z);
          int t = z ^ zz ^ prod(zz, zz);
          assert(t == 0 || t == 1);
          freq |= t << (3 * r + bit);
        }
      assert(freq && !mark[freq]);
      mark[freq] = W(1) << j;
    }
  ifstream g("classes-" + to_string(k) + ".csv");
  string row;
  getline(g, row);
  int count = 0;
  set<Hist> hists;
  while (getline(g, row)) {
    istringstream in(row.substr(0, row.find(',')));
    W active = (W(1) << n) - 1;
    int j;
    while (in >> j) {
      assert(j >= 1 && j <= n);
      active ^= W(1) << (j - 1);
    }
    assert(__builtin_popcountll(active) == k);
    Vec eig;
    for (int i = 0; i < M; i++) {
      int weight = __builtin_popcountll(nz[i] & active);
      assert(i == 0 || weight >= d);
      eig[i] = weight == d;
    }
    Vec b = eig;
    transform(eig);
    // XOR convolution counts common neighbors. Two further matrices have
    // entries b_ij squared and cubed, where b_ij is the common-neighbor count.
    Vec t = eig, sq, cube;
    for (auto &x : t)
      x *= x;
    transform(t);
    Hist hist;
    for (int i = 0; i < M; i++) {
      assert(t[i] >= 0 && t[i] % M == 0);
      t[i] /= M;
      assert(t[i] < M);
      if (b[i])
        hist[t[i]]++;
      sq[i] = t[i] * t[i];
      cube[i] = sq[i] * t[i];
    }
    assert(!hist.empty());
    if (k == 38) {
      cout << row.substr(0, row.find(',')) << " erased";
      for (auto [c, m] : hist)
        cout << " " << c << ":" << m;
      cout << endl;
    }
    hists.insert(hist);
    count++;
    // Each transformed entry has absolute value at most 4096^4, within int64.
    transform(sq);
    transform(cube);
    using Key = array<long long, 3>;
    set<Key> selected;
    for (int i = 1; i < M; i++)
      if (mark[i] & active)
        selected.insert({eig[i], sq[i], cube[i]});
    for (int i = 1; i < M; i++)
      if (!(mark[i] & active))
        assert(!selected.count({eig[i], sq[i], cube[i]}));
  }
  assert(count > 0 && (int)hists.size() == count);
  cout << "n " << k << " neighborhood degree lists " << hists.size()
       << " spectral separations " << count << endl;
}
int main() {
  for (int n = 26; n <= 29; n++)
    run(29, n, n - 6);
  for (int n = 34; n <= 39; n++)
    run(39, n, n - 7);
  for (int n = 43; n <= 44; n++)
    run(44, n, n - 8);
}
