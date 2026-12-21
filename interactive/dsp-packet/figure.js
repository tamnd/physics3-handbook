/* M2, chapter 10, fig:dsp-packet-move. A Gaussian packet: a sum of 401 waves cos(k x - omega(k) t) with the weights
   exp(-(k - k_0)^2 w_0^2/4), k from k_0 - 10/w_0 to k_0 + 10/w_0, as _m2_10a.packet of the still picture with 401
   waves in place of 801, normalised so that the peak at t = 0 is 1. Units: lambda_0 = 1 (k_0 = 2 pi), g = 1. The
   medium is omega = v_g k (no dispersion) or deep water, omega = sqrt(g |k|), with v_g = 0.199 in both. The readout
   comes from eq:dsp-packet-width: w = w_0 sqrt(1 + (t/t_s)^2), t_s = w_0^2/(2|omega''|), omega'' = -0.0159, and the
   height of the peak sqrt(w_0/w). The time is in units of t_s = 70.9 for w_0 = 1.5, the packet of the still
   picture, figs/M2/m2-10-packet-move.py. The grey packets are the three rows of the still for the chosen medium
   (w_0 = 1.5 at t = 0, t_s and 2 t_s), all on one line; at the start values the red packet replaces the middle one.
   The live packet has its envelope dashed and a vertical line at v_g t. The flat tails, where the envelope
   is below 0.004, are left out, so that the axis shows there. The names of the grey packets sit on the top
   row, the name of the red packet on the second row, so that no curve reaches a name. */
phbFigure("dsp-packet", (function () {
  var W = 340, H = 200, X0 = 22, XS = 6.2, XA = -8, XB = 40, YC = 108, S = 52, NX = 600, NK = 401;
  var K0 = 2 * Math.PI, VG = 0.5 * Math.sqrt(1 / K0), WPP = -0.25 * Math.pow(K0, -1.5);
  var TS1 = 1.5 * 1.5 / (2 * Math.abs(WPP)), cache = {};

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(x) { return X0 + XS * (x - XA); }
  function Y(y) { return YC - S * y; }
  function omega(m, k) { return m === 1 ? VG * k : Math.sqrt(Math.abs(k)); }
  // the packet at the points x_i = XA + (XB - XA) i/NX: [y, envelope]
  function packet(m, w0, tt) {
    var re = new Float64Array(NX + 1), im = new Float64Array(NX + 1), norm = 0, i, j;
    for (j = 0; j < NK; j++) {
      var k = K0 - 10 / w0 + 20 / w0 * j / (NK - 1), a = Math.exp(-(k - K0) * (k - K0) * w0 * w0 / 4);
      var ph = omega(m, k) * tt;
      norm += a;
      for (i = 0; i <= NX; i++) {
        var p = k * (XA + (XB - XA) * i / NX) - ph;
        re[i] += a * Math.cos(p);
        im[i] += a * Math.sin(p);
      }
    }
    var y = [], e = [];
    for (i = 0; i <= NX; i++) { y.push(re[i] / norm); e.push(Math.sqrt(re[i] * re[i] + im[i] * im[i]) / norm); }
    return [y, e];
  }
  // a curve over the points where the envelope es is above 0.004 (the flat tails are left to the axis)
  function poly(c, ys, es) {
    var segs = [], cur = [];
    for (var i = 0; i <= NX; i++) {
      if (es[i] > 0.004) cur.push(f(X(XA + (XB - XA) * i / NX)) + "," + f(Y(ys[i])));
      else if (cur.length) { segs.push(cur); cur = []; }
    }
    if (cur.length) segs.push(cur);
    return segs.filter(function (q) { return q.length > 1; }).map(function (q) {
      return '<polyline class="' + c + '" points="' + q.join(" ") + '"/>';
    }).join("");
  }
  function sym(s, sub) {
    return '<tspan class="it">' + s + "</tspan>" + (sub ? '<tspan class="sub" dy="3">' + sub + "</tspan>" : "");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var T = v.t * TS1, ts = v.m === 1 ? null : v.w0 * v.w0 / (2 * Math.abs(WPP));
      var wr = ts === null ? 1 : Math.sqrt(1 + (T / ts) * (T / ts));
      var say = v.t === 0 ? "start" : v.m === 1 ? "none" : "water";
      return { xp: VG * T, wr: wr, pk: Math.sqrt(1 / wr), w: v.w0 * wr, ts: ts, vg: VG, wpp: WPP, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = 0; k <= 40; k += 10) {
        out.push(ln("grid", X(k), Y(1.1), X(k), Y(-1.1)), tx("num", X(k), Y(-1.1) + 13, String(k)));
      }
      out.push(ln("axis", X(XA), YC, X(XB), YC));
      out.push(tx("lab", W - 4, Y(-1.1) + 28, sym("x") + "/" + sym("λ", "0"), "end"));
      // the three packets of the still for this medium, computed once, without the one that the red packet replaces
      if (!cache[v.m]) cache[v.m] = [0, 1, 2].map(function (i) { return packet(v.m, 1.5, i * TS1); });
      var names = ["0", sym("t", "s"), "2" + sym("t", "s")];
      [0, 1, 2].forEach(function (i) {
        if (v.w0 === 1.5 && v.t === i) return;
        out.push(poly("muted", cache[v.m][i][0], cache[v.m][i][1]));
        out.push(ln("grid", X(VG * i * TS1), 22, X(VG * i * TS1), Y(1.1)));
        out.push(tx("num", X(VG * i * TS1), 16, sym("t") + " = " + names[i]));
      });
      // the red packet at the time t, its envelope and the line at v_g t
      var p = packet(v.m, v.w0, v.t * TS1), xp = X(m.xp);
      out.push(poly("ref", p[1], p[1]), poly("path", p[0], p[1]));
      out.push(ln("muted", xp, Y(1.1), xp, Y(-1.1)));
      var lx = Math.max(X(XA) + 30, Math.min(X(XB) - 30, xp));
      out.push(tx("lab a", lx, 36, sym("t") + " = " + t.num(v.t, 2) + " " + sym("t", "s")));
      return out.join("");
    },
  };
})());
