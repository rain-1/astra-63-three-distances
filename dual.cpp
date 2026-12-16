#ifdef NDEBUG
#error Keep assertions enabled
#endif
#include <bits/stdc++.h>
using namespace std;
using M = __uint128_t;
int mul(int x, int y) {
  int z = 0;
  while (y) {
    if (y & 1)
      z ^= x;
    x = 2 * x ^ (x & 4 ? 11 : 0);
    y >>= 1;
  }
  return z;
}
int sizeM(M m) {
  return __builtin_popcountll(m) + __builtin_popcountll(m >> 64);
}
int first(M m) {
  return uint64_t(m) ? __builtin_ctzll(m) : 64 + __builtin_ctzll(m >> 64);
}
M bit(int p) { return M(1) << p; }
M L[73], All = bit(73) - 1;

long long cnt[20], pass[20], hits[20];
// Pick one private point on each tangent, then complete from uncovered points.
void fill(M singles, M priv, M un, int t, int n, M pts) {
  if (t == 0 && sizeM(pts) == 25) {
    hits[n]++;
    if (hits[n] <= 3)
      cout << "found " << n << endl;
    return;
  }
  if (sizeM(singles) < t || sizeM(pts) + t + sizeM(un) < 25)
    return;
  M todo = t ? singles : un;
  while (todo) {
    int i = first(todo);
    todo &= todo - 1;
    for (M choices = t ? L[i] & priv : bit(i); choices;
         choices &= choices - 1) {
      int j = first(choices);
      bool ok = true;
      for (M ll = L[j]; ll; ll &= ll - 1)
        if (sizeM(L[first(ll)] & pts) >= 4) {
          ok = false;
          break;
        }
      if (ok)
        fill(t ? todo : 0, priv, t ? un : todo, t - (t != 0), n, pts | bit(j));
    }
  }
}
void check(M sel, M a, M b, int n) {
  M free = 0;
  for (M s = sel; s; s &= s - 1) {
    int x = first(s);
    if (L[x] & ~b)
      free |= bit(x);
  }
  assert(n <= 15);
  int t = n == 14 ? 9 : 11;
  if (sizeM(free) < t || sizeM(All ^ a) < 25 - t)
    return;
  pass[n]++;
  fill(free, a & ~b, All ^ a, t, n, 0);
}
// a,b,c track points on at least one, two, three selected lines.
void go(M sel, M a, M b, M c, M rem, int n) {
  cnt[n]++;
  if (n >= 14)
    check(sel, a, b, n);
  if (n == 16)
    return;
  while (rem && sizeM(rem) + n >= 14) {
    int x = first(rem);
    rem &= rem - 1;
    M l = L[x], r = rem;
    assert(!(l & c));
    for (M q = l & b; q; q &= q - 1)
      r &= ~L[first(q)];
    go(sel | bit(x), a | l, b | (a & l), c | (b & l), r, n + 1);
  }
}
int main() {
  vector<array<int, 3>> V = {
      {1, 0, 0}, {0, 1, 0}, {1, 1, 0}, {0, 0, 1}, {1, 0, 1}};
  for (int x = 0; x < 8; x++)
    for (int y = 0; y < 8; y++)
      for (int z = 0; z < 8; z++)
        if ((x ? x : y ? y : z) == 1) {
          array<int, 3> p{x, y, z};
          if (find(V.begin(), V.end(), p) == V.end())
            V.push_back(p);
        }
  for (int i = 0; i < 73; i++)
    for (int j = 0; j < 73; j++) {
      int z = 0;
      for (int k = 0; k < 3; k++)
        z ^= mul(V[i][k], V[j][k]);
      if (!z)
        L[i] |= bit(j);
    }
  M a = 0, b = 0, c = 0;
  for (int i = 0; i < 5; i++) {
    c |= b & L[i];
    b |= a & L[i];
    a |= L[i];
  }
  assert(c == (bit(1) | bit(3)));
  go(31, a, b, c, All & ~(31 | L[1] | L[3]), 5);
  for (int i = 5; i <= 17; i++)
    cout << i << " " << cnt[i] << " " << pass[i] << " " << hits[i] << endl;
  assert(cnt[14] == 1035454 && cnt[15] == 51874 && !cnt[16] && !hits[14] &&
         !hits[15]);
}
