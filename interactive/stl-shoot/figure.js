/* F4, chapter 8, fig:stl-shoot. Shooting for the modes of the hanging chain, with a bead of the mass ratio m at
   its lower end: ((u + m) X')' + Lam X = 0 with u = x/L and Lam = lam L, stepped up from the lower end as
   X' = Z/(u + m), Z' = -Lam X, with X(0) = 1 and Z(0) = -Lam m (for m = 0 the start uses X'(0) = -Lam X(0)).
   Runge-Kutta of order four with 200 steps, as figs/F4/_f4_08b.py. The reader sets Lam from 0.5 to 12 and m from
   0 to 2. (a) The shot, divided by its widest swing X_max, with the height up the page, and the hook (open dot).
   (b) The share X(1)/X_max against Lam from 0 to 12 for the set m (100 steps a shot), with the set Lam as a dot.
   The readout gives the miss X(1), the share and the count of zeros of the shot inside the chain. Computed by
   stepping the equation. At the start, Lam = 1.2 and m = 0, the shot is the dashed one of figs/F4/f4-08-shoot.py:
   the miss is 0.11543. */
phbFigure("stl-shoot", (function () {
  var W = 400, H = 240;
  var AX0 = 40, AX1 = 170, AT = 30, AB = 200;                  // (a) X/X_max from -1.05 to 1.05
  var BX0 = 226, BX1 = 388, BT = 30, BB = 200;                 // (b) Lam from 0 to 12, share from -1.05 to 1.05

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function minus(s) { return s.charAt(0) === "-" ? "−" + s.slice(1) : s; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function get(v, k, a, b, d) { var x = Number(v[k]); return clamp(isNaN(x) ? d : x, a, b); }
  function shoot(lam, m, steps) {
    var h = 1 / steps, x = 1, z = -lam * m, u = 0, xs = [1], k, k1, k2, k3, k4;
    function fn(uu, xx, zz) { var p = uu + m; return [p === 0 ? -lam * xx : zz / p, -lam * xx]; }
    for (k = 0; k < steps; k++) {
      k1 = fn(u, x, z);
      k2 = fn(u + h / 2, x + h / 2 * k1[0], z + h / 2 * k1[1]);
      k3 = fn(u + h / 2, x + h / 2 * k2[0], z + h / 2 * k2[1]);
      k4 = fn(u + h, x + h * k3[0], z + h * k3[1]);
      x += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]);
      z += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]);
      u += h;
      xs.push(x);
    }
    return xs;
  }
  function widest(xs) { var w = 0, k; for (k = 0; k < xs.length; k++) { w = Math.max(w, Math.abs(xs[k])); } return w; }
  function PX(y) { return AX0 + (AX1 - AX0) * (y + 1.05) / 2.1; }
  function PY(u) { return AB - (AB - AT) * u; }
  function QX(q) { return BX0 + (BX1 - BX0) * q / 12; }
  function QY(s) { return BB - (BB - BT) * (s + 1.05) / 2.1; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lam = get(v, "lam", 0.5, 12, 1.2), m = get(v, "m", 0, 2, 0), xs = shoot(lam, m, 200), n = xs.length;
      var zeros = 0, k, miss = xs[n - 1], share = miss / widest(xs), say;
      for (k = 1; k < n - 1; k++) { if ((xs[k] < 0) !== (xs[k - 1] < 0)) { zeros += 1; } }
      if (Math.abs(share) < 0.005) { say = "lands"; }
      else if (share > 0) { say = "right"; }
      else { say = "left"; }
      return { miss: miss, share: share, zeros: zeros, say: say };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var lam = get(v, "lam", 0.5, 12, 1.2), mb = get(v, "m", 0, 2, 0), xs = shoot(lam, mb, 200), w = widest(xs);
      var pts = [], k, q, ys;
      // (a) the shot
      out.push(ln("axis", AX0, AB, AX1 + 6, AB), ln("axis", AX0, AB, AX0, AT - 6), ln("grid", PX(0), AB, PX(0), AT));
      [-1, 0, 1].forEach(function (y) {
        out.push(ln("tick", PX(y), AB, PX(y), AB - 4), tx("num", PX(y), AB + 13, minus(String(y))));
      });
      [0, 0.5, 1].forEach(function (u) {
        out.push(ln("tick", AX0, PY(u), AX0 + 4, PY(u)),
                 tx("num", AX0 - 4, PY(u) + 3.5, tr.num(u, u === 0.5 ? 1 : 0), "end"));
      });
      for (k = 0; k < xs.length; k++) { pts.push(f(PX(xs[k] / w)) + "," + f(PY(k / (xs.length - 1)))); }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="body" cx="' + f(PX(0)) + '" cy="' + f(PY(1)) + '" r="4"/>');
      if (mb > 0) {
        out.push('<circle class="dot" cx="' + f(PX(1 / w)) + '" cy="' + f(PY(0)) + '" r="' + f(2 + 1.5 * mb) + '"/>');
      }
      out.push(tx("num", AX1 + 6, AB + 27, it("X") + "/" + it("X") + '<tspan class="sub" dy="3">max</tspan>', "end"));
      out.push(tx("lab", AX0 + 6, AT - 10, it("u"), "start"));
      // (b) the share against Lam
      out.push(ln("axis", BX0, QY(0), BX1 + 6, QY(0)), ln("axis", BX0, BB, BX0, BT - 6));
      [4, 8, 12].forEach(function (x) {
        out.push(ln("tick", QX(x), QY(0), QX(x), QY(0) - 4), tx("num", QX(x), QY(0) + 13, String(x)));
      });
      [-1, 1].forEach(function (s) {
        out.push(ln("tick", BX0, QY(s), BX0 + 4, QY(s)), tx("num", BX0 - 4, QY(s) + 3.5, minus(String(s)), "end"));
      });
      pts = [];
      for (k = 0; k <= 120; k++) {
        q = 12 * k / 120;
        ys = shoot(q, mb, 100);
        pts.push(f(QX(q)) + "," + f(QY(ys[ys.length - 1] / widest(ys))));
      }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(QX(lam)) + '" cy="' + f(QY(m.share)) + '" r="3.5"/>');
      out.push(tx("lab", BX1 + 6, QY(0) + 27, "Λ", "end"));
      out.push(tx("num", BX0 + 6, BT - 10, it("X") + "(1)/" + it("X") + '<tspan class="sub" dy="3">max</tspan>',
                  "start"));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      out.push(tx("lab a", BX1, H - 10, "Λ = " + tr.num(lam, 2) + ", " + it("m") + " = " + tr.num(mb, 2), "end"));
      return out.join("");
    },
  };
})());
