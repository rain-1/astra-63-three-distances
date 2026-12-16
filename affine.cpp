#ifdef NDEBUG
#error Keep assertions enabled
#endif
#include <bits/stdc++.h>
using namespace std;
using W = uint64_t;
int mul(int a, int b) {
  int s = 0;
  while (b) {
    if (b & 1)
      s ^= a;
    b >>= 1;
    a = (a << 1) ^ (a & 4 ? 11 : 0);
  }
  return s;
}
int scaled(int x, int a, bool square = false) {
  int s = 0;
  for (int i = 0; i < 8; i++)
    if (x >> i & 1)
      s |= 1 << mul(a, square ? mul(i, i) : i);
  return s;
}
vector<W> row[8];
W point[8][8];
long long counts[9], exceptional;
using Grid = array<int, 8>;
Grid chosen;
set<Grid> grids;
int trans(int p, int a) {
  int s = 0;
  for (int i = 0; i < 8; i++)
    if (p >> i & 1)
      s |= 1 << (a ^ i);
  return s;
}
// Undo Frobenius and row origin, then quotient by x -> ax+bz+c.
void save() {
  Grid g = chosen;
  for (int h = 0; h < 3; h++) {
    for (int t = 0; t < 8; t++) {
      Grid best;
      best.fill(256);
      for (int a = 1; a < 8; a++)
        for (int b = 0; b < 8; b++)
          for (int c = 0; c < 8; c++) {
            Grid key;
            for (int z = 0; z < 8; z++)
              key[z] = trans(scaled(g[z ^ t], a), mul(b, z) ^ c);
            best = min(best, key);
          }
      grids.insert(best);
    }
    Grid old = g;
    for (int z = 0; z < 8; z++)
      g[mul(z, z)] = scaled(old[z], 1, true);
  }
}
void check();
// Bits in the five words stand for lines containing at least 1 through 5
// points.
void visit(int y, W a, W b, W c, W d, W e) {
  counts[y]++;
  if (y == 8) {
    int f[6] = {64 - __builtin_popcountll(a), 1 + __builtin_popcountll(a ^ b),
                __builtin_popcountll(b ^ c),  __builtin_popcountll(c ^ d),
                __builtin_popcountll(d ^ e),  8 + __builtin_popcountll(e)};
    int cost = 0;
    for (int i = 0; i <= 5; i++)
      cost += 60 * f[i] / (i + 1);
    if (f[0] == 0 && f[1] == 9 && f[3] == 16 && f[5] == 48) {
      exceptional++;
      save();
    } else
      assert(cost == 1086 && f[0] == 4 && f[1] == 5 && f[4] == 28 &&
             f[5] == 36);
    return;
  }
  if (y >= 5)
    for (int j = y; j < 8; j++) {
      int n = 0;
      for (int i = 1; i < 8; i++)
        n += !(point[j][i] & e);
      if (n < 4)
        return;
    }
  for (W x : row[y])
    if (!(x & e)) {
      chosen[y] = x & 255;
      visit(y + 1, a | x, b | (x & a), c | (x & b), d | (x & c), e | (x & d));
    }
}
int main() {
  for (int y = 0; y < 8; y++)
    for (int i = 0; i < 8; i++)
      for (int s = 0; s < 8; s++)
        point[y][i] |= W(1) << (8 * s + (i ^ mul(s, y)));
  for (int t = 0; t <= 1; t++) {
    fill(counts, counts + 9, 0);
    for (int y = 0; y < 8; y++) {
      row[y].clear();
      for (int p = 0; p < 256; p++)
        if (__builtin_popcount(p) == 4 && (p & 1) == (y == 0 ? t : 0)) {
          if (y == 0) {
            int m = p;
            for (int h = 0; h < 3; h++) {
              for (int u = 1; u < 8; u++)
                m = min(m, scaled(p, u));
              p = scaled(p, 1, true);
            }
            if (p != m)
              continue;
          }
          W x = 0;
          for (int i = 0; i < 8; i++)
            if (p >> i & 1)
              x |= point[y][i];
          row[y].push_back(x);
        }
    }
    visit(0, 0, 0, 0, 0, 0);
    cout << "t " << t;
    for (auto i : counts)
      cout << " " << i;
    cout << " exceptional " << exceptional << endl;
  }
  cout << "grids " << grids.size() << endl;
  check();
}
struct Plan {
  array<W, 7> sig{};
  W key = 0;
  array<int, 4> pts{};
};
long long pairsChecked = 0, parity = 0, good = 0;
void test(Grid g, Grid f) {
  ++pairsChecked;
  vector<Plan> opts[8];
  for (int z = 0; z < 8; z++) {
    vector<int> x, y;
    for (int i = 0; i < 8; i++) {
      if (g[z] >> i & 1)
        x.push_back(i);
      if (f[z] >> i & 1)
        y.push_back(i);
    }
    do {
      Plan p;
      bool ok = true;
      for (int j = 0; j < 4; j++)
        p.pts[j] = x[j] * 8 + y[j];
      for (int s = 1; s < 8; s++) {
        int cnt[8] = {};
        for (int j = 0; j < 4; j++) {
          int u = x[j] ^ mul(s, y[j]);
          if (++cnt[u] > 2)
            ok = false;
          for (int t = 0; t < 8; t++)
            p.sig[s - 1] ^= W(1) << (8 * t + (u ^ mul(t, z)));
        }
      }
      // A necessary key for equal signatures. Check all 448 bits on collision.
      p.key = p.sig[0];
      if (ok)
        opts[z].push_back(p);
    } while (next_permutation(y.begin(), y.end()));
  }
  struct Half {
    W key;
    array<const Plan *, 4> p;
  };
  vector<Half> left;
  for (auto &a : opts[0])
    for (auto &b : opts[1])
      for (auto &c : opts[2])
        for (auto &d : opts[3])
          left.push_back({a.key ^ b.key ^ c.key ^ d.key, {&a, &b, &c, &d}});
  sort(left.begin(), left.end(),
       [](auto &x, auto &y) { return x.key < y.key; });
  for (auto &a : opts[4])
    for (auto &b : opts[5])
      for (auto &c : opts[6])
        for (auto &d : opts[7]) {
          W key = a.key ^ b.key ^ c.key ^ d.key;
          for (auto it = lower_bound(left.begin(), left.end(), key,
                                     [](auto &x, W y) { return x.key < y; });
               it != left.end() && it->key == key; ++it) {
            auto q = it->p;
            const Plan *p[] = {q[0], q[1], q[2], q[3], &a, &b, &c, &d};
            bool ok = true;
            for (int j = 0; j < 7; j++) {
              W mask = 0;
              for (auto x : p)
                mask ^= x->sig[j];
              if (mask) {
                ok = false;
                break;
              }
            }
            if (!ok)
              continue;
            parity++;
            for (int s = 1; s < 8 && ok; s++)
              for (int t = 0; t < 8 && ok; t++) {
                int cnt[8] = {};
                for (int z = 0; z < 8; z++)
                  for (int v : p[z]->pts)
                    if (++cnt[(v >> 3) ^ mul(s, v & 7) ^ mul(t, z)] > 6)
                      ok = false;
              }
            if (ok) {
              good++;
              cout << "FOUND ";
              for (auto x : p)
                for (auto v : x->pts)
                  cout << v << " ";
              cout << endl;
              exit(1);
            }
          }
        }
}
void check() {
  assert(grids.size() == 168 && exceptional == 70);
  set<Grid> unseen = grids;
  while (!unseen.empty()) {
    Grid g = *unseen.begin();
    // A common change of the row parameter need only be factored out once.
    for (int u = 1; u < 8; u++)
      for (int t = 0; t < 8; t++) {
        Grid best;
        best.fill(256);
        for (int a = 1; a < 8; a++)
          for (int b = 0; b < 8; b++)
            for (int c = 0; c < 8; c++) {
              Grid key;
              for (int z = 0; z < 8; z++)
                key[z] = trans(scaled(g[mul(u, z) ^ t], a), mul(b, z) ^ c);
              best = min(best, key);
            }
        unseen.erase(best);
      }
    assert(!unseen.count(g));
    for (auto f : grids)
      test(g, f);
    cout << "pairs " << pairsChecked << " even " << parity << " solutions "
         << good << endl;
  }
  assert(pairsChecked == 504 && parity == 10681260 && good == 0);
}
