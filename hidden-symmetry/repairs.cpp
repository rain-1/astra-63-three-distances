#ifdef NDEBUG
#error Keep assertions enabled
#endif
#include <bits/stdc++.h>
using namespace std;
using W = uint64_t;
int mul(int a, int b) {
  int c = 0;
  while (b) {
    if (b & 1)
      c ^= a;
    b >>= 1;
    a = (a << 1) ^ (a & 4 ? 11 : 0);
  }
  return c;
}
using P = array<int, 4>;
vector<P> V;
int dot(P x, P y) {
  int d = 0;
  for (int j = 0; j < 4; j++)
    d ^= mul(x[j], y[j]);
  return d;
}
int norm(P v) {
  for (int a : v)
    if (a) {
      for (int b = 1; b <= 7; b++)
        if (mul(a, b) == 1) {
          for (int &x : v)
            x = mul(x, b);
          return find(V.begin(), V.end(), v) - V.begin();
        }
    }
  abort();
}
int wt(W x) { return __builtin_popcountll(x); }
int first(W x) { return __builtin_ctzll(x); }
W bit(int p) { return W(1) << p; }
int N, cap, inside[585], out, limit;
W planes[585], blocks[64], cover[64];
map<W, vector<int>> alternatives;
long long countBySize[50];
void dfs(W remaining, W pool, W chosen, int depth) {
  // Stop as soon as every tight plane through the proposed column was hit.
  if (!remaining) {
    countBySize[depth]++;
    alternatives[chosen].push_back(out);
    return;
  }
  if (depth == limit)
    return;
  int best = 100;
  W opts = 0;
  for (W r = remaining; r; r &= r - 1) {
    W w = blocks[first(r)] & pool;
    if (wt(w) < best) {
      opts = w;
      best = wt(w);
      if (!best)
        return;
    }
  }
  // Upper bound on coverage by one more deletion.
  int m = 0;
  for (W q = pool; q; q &= q - 1)
    m = max(m, wt(cover[first(q)] & remaining));
  if (m * (limit - depth) < wt(remaining))
    return;
  // Branch on the least available member chosen from this uncovered block.
  for (; opts; opts &= opts - 1) {
    int k = first(opts);
    pool ^= bit(k);
    dfs(remaining & ~cover[k], pool, chosen | bit(k), depth + 1);
  }
}
int main(int argc, char **argv) {
  assert(argc == 2);
  N = atoi(argv[1]);
  assert(N == 29 || N == 39 || N == 44);
  limit = N == 29 ? 3 : N == 39 ? 7 : 4;
  for (int x = 0; x < 4096; x++) {
    P p{x >> 9, x >> 6 & 7, x >> 3 & 7, x & 7};
    for (int a : p)
      if (a) {
        if (a == 1)
          V.push_back(p);
        break;
      }
  }
  assert(V.size() == 585);
  ifstream f("G" + to_string(N) + ".txt");
  vector<P> pts(N);
  for (int j = 0; j < 4; j++)
    for (P &p : pts) {
      char t;
      f >> t;
      p[j] = t - '0';
    }
  for (int j = 0; j < N; j++)
    inside[norm(pts[j])] = j + 1;
  for (int i = 0; i < 585; i++) {
    for (int j = 0; j < N; j++)
      if (!dot(V[i], pts[j]))
        planes[i] |= bit(j);
    cap = max(cap, wt(planes[i]));
  }
  for (out = 0; out < 585; out++) {
    int l = 0;
    fill(cover, cover + 64, 0);
    for (int i = 0; i < 585; i++)
      if (wt(planes[i]) == cap && !dot(V[i], V[out])) {
        assert(l < 63);
        blocks[l] = planes[i];
        for (W r = planes[i]; r; r &= r - 1)
          cover[first(r)] |= bit(l);
        l++;
      }
    assert(l > 0 && l < 64);
    W pool = bit(N) - 1;
    if (inside[out])
      pool ^= bit(inside[out] - 1);
    dfs(bit(l) - 1, pool, 0, 0);
  }
  cout << "size " << N << " cap " << cap << " budget " << limit << " hits";
  for (int j = 0; j <= limit; j++)
    cout << " " << countBySize[j];
  cout << endl;
  map<int, map<int, int>> hist;
  int kept = 0, obstructed = 0, ways = 0;
  for (auto &[r, vs] : alternatives) {
    assert(wt(r) == limit);
    sort(vs.begin(), vs.end());
    assert(unique(vs.begin(), vs.end()) == vs.end());
    hist[wt(r)][vs.size()]++;
    if (!kept++) {
      cout << "erase ";
      for (W t = r; t; t &= t - 1)
        cout << first(t) + 1 << " ";
      cout << "insert";
      for (int v : vs) {
        cout << " ";
        for (int x : V[v])
          cout << x;
      }
      cout << endl;
    }
    // Determine the maximum allowed multiplicity of each replacement
    // after the indicated deletions. A sum below limit prevents a full trade.
    int maxTotal = 0;
    for (int v : vs) {
      int mult = cap;
      for (int i = 0; i < 585; i++)
        if (!dot(V[i], V[v]))
          mult = min(mult, cap - wt(planes[i] & ~r));
      assert(mult >= 1);
      maxTotal += mult;
      ways++;
      if (inside[v])
        obstructed++;
    }
    if (maxTotal >= limit) {
      cerr << "check needed " << r << " " << maxTotal << endl;
      return 1;
    }
  }
  for (auto [n, h] : hist) {
    cout << n;
    for (auto [j, k] : h)
      cout << " " << j << ":" << k;
    cout << endl;
  }
  cout << "alternative columns " << ways << " of which repeated " << obstructed
       << " full trades 0" << endl;
  assert(ways == (N == 29 ? 91 : N == 39 ? 149760 : 96));
}
