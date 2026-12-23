/* B1, chapter 6, fig:cok-biot. A sphere at T0 put into a fluid at Tf, with the flux h (Tf - Ts) at its surface
   (eq:cok-surface-flux). With theta = (T - Tf)/(T0 - Tf), Fo = D t / R^2 and Bi = h R / k (eq:cok-biot),
       theta = sum_n C_n exp(-z_n^2 Fo) sin(z_n r/R)/(z_n r/R),  1 - z_n cot z_n = Bi,
       C_n = 4 (sin z_n - z_n cos z_n)/(2 z_n - sin 2 z_n),
   as figs/B1/b1-06-biot.py: 80 roots by bisection, one in each interval (j pi, (j + 1) pi), and the sum stops when
   z_n^2 Fo passes 45. The reader sets log10 Bi and log10 Fo. Left: theta across the sphere at that time, the fluid
   at theta = 0 beyond the surface, and for Bi <= 1 the lumped model theta = exp(-3 Bi Fo) (eq:cok-lumped-tau)
   dotted. Right: the centre and the surface against Fo on a logarithmic axis, with the lumped model. */
phbFigure("cok-biot", (function () {
  var W = 480, H = 240, YT = 34, YB = 204;
  var XL0 = 40, XL1 = 214, RX = 1.25, XR0 = 268, XR1 = 462, LF0 = -3, LF1 = 2;
  var cache = {};
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function roots(bi) {                 // the roots z_n and the weights C_n
    var key = bi.toPrecision(12);
    if (cache[key]) return cache[key];
    var z = [], c = [], j, i, lo, hi, mid;
    function g(x) { return 1 - x / Math.tan(x) - bi; }
    for (j = 0; j < 80; j++) {
      lo = j * Math.PI + 1e-9; hi = (j + 1) * Math.PI - 1e-9;
      for (i = 0; i < 80; i++) {
        mid = (lo + hi) / 2;
        if (g(lo) * g(mid) <= 0) hi = mid; else lo = mid;
      }
      mid = (lo + hi) / 2;
      z.push(mid);
      c.push(4 * (Math.sin(mid) - mid * Math.cos(mid)) / (2 * mid - Math.sin(2 * mid)));
    }
    cache[key] = { z: z, c: c };
    return cache[key];
  }
  function theta(q, rf, fo) {
    var tot = 0, n, zn;
    for (n = 0; n < q.z.length; n++) {
      zn = q.z[n];
      if (zn * zn * fo > 45) break;
      tot += q.c[n] * Math.exp(-zn * zn * fo) * (rf === 0 ? 1 : Math.sin(zn * rf) / (zn * rf));
    }
    return tot;
  }
  function clip(x) { return Math.min(1, Math.max(0, x)); }
  function sig(t, x) {                 // two figures, or the whole number above 10
    var d = Math.max(0, 1 - Math.floor(Math.log(x) / Math.LN10 + 1e-9));
    return t.num(x, d);
  }
  function PY(th) { return YB - (YB - YT) * th; }
  function PXL(r) { return XL0 + (XL1 - XL0) * r / RX; }
  function PXR(l) { return XR0 + (XR1 - XR0) * (l - LF0) / (LF1 - LF0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var bi = Math.pow(10, v.lb), fo = Math.pow(10, v.lf), q = roots(bi);
      return { thc: theta(q, 0, fo), ths: theta(q, 1, fo), z1: q.z[0], bi: bi, fo: fo,
        say: v.lb <= -1 + 1e-9 ? "small" : v.lb >= 1 - 1e-9 ? "large" : "mid" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var q = roots(m.bi), lump = v.lb <= 1e-9;
      // left: theta across the sphere and the fluid
      out.push('<rect class="fill-grid" x="' + f(PXL(1)) + '" y="' + YT + '" width="' + f(XL1 - PXL(1)) +
        '" height="' + (YB - YT) + '"/>');
      for (k = 0; k <= 2; k++) out.push(ln("grid", XL0, PY(0.5 * k), XL1, PY(0.5 * k)));
      for (k = 0; k <= 2; k++) out.push(tx("num", XL0 - 4, PY(0.5 * k) + 3.5, t.num(0.5 * k, k === 1 ? 1 : 0), "end"));
      for (k = 1; k <= 2; k++) out.push(ln("tick", PXL(0.5 * k), YB, PXL(0.5 * k), YB + 3), tx("num", PXL(0.5 * k), YB + 13, t.num(0.5 * k, k === 1 ? 1 : 0)));
      if (lump) out.push(ln("ref", XL0, PY(Math.exp(-3 * m.bi * m.fo)), PXL(1), PY(Math.exp(-3 * m.bi * m.fo))));
      var pts = [];
      for (k = 0; k <= 80; k++) pts.push(f(PXL(k / 80)) + "," + f(PY(clip(theta(q, k / 80, m.fo)))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(ln("line", PXL(1), PY(0), XL1, PY(0)));
      out.push('<circle class="dot" cx="' + f(PXL(0)) + '" cy="' + f(PY(clip(m.thc))) + '" r="3.5"/>');
      out.push('<circle class="dot-a" cx="' + f(PXL(1)) + '" cy="' + f(PY(clip(m.ths))) + '" r="3.5"/>');
      // the word at the top of the strip, or at its foot when the surface dot is up there
      out.push(tx("num", (PXL(1) + XL1) / 2, m.ths > 0.8 ? YB - 8 : YT + 10, vi ? "chất lưu" : "fluid"));
      out.push(ln("axis", XL0, YB, XL1, YB), ln("axis", XL0, YB, XL0, YT - 6));
      out.push(tx("lab", XL0 + 4, YT - 10, it("θ"), "start"));
      out.push(tx("num", XL1, YB + 28, it("r") + "/" + it("R"), "end"));
      out.push(tx("num", PXL(1) - 4, YT - 10, "Bi = " + sig(t, m.bi), "end"));

      // right: the centre and the surface against log10 Fo
      for (k = 0; k <= 2; k++) out.push(ln("grid", XR0, PY(0.5 * k), XR1, PY(0.5 * k)));
      for (k = 0; k <= 2; k++) out.push(tx("num", XR0 - 4, PY(0.5 * k) + 3.5, t.num(0.5 * k, k === 1 ? 1 : 0), "end"));
      for (k = LF0; k <= LF1; k++) {
        out.push(ln("tick", PXR(k), YB, PXR(k), YB + 3));
        // the first label starts at the axis, clear of the 0 of the theta axis
        out.push(k === LF0 ? tx("num", XR0 - 1, YB + 13, t.num(Math.pow(10, k), -k), "start") :
          tx("num", PXR(k), YB + 13, t.num(Math.pow(10, k), Math.max(0, -k))));
      }
      var a = [], b = [], c = [];
      for (k = 0; k <= 200; k++) {
        var l = LF0 + (LF1 - LF0) * k / 200, fo = Math.pow(10, l);
        a.push(f(PXR(l)) + "," + f(PY(clip(theta(q, 0, fo)))));
        b.push(f(PXR(l)) + "," + f(PY(clip(theta(q, 1, fo)))));
        c.push(f(PXR(l)) + "," + f(PY(Math.exp(-3 * m.bi * fo))));
      }
      if (lump) out.push('<polyline class="ref" points="' + c.join(" ") + '"/>');
      out.push('<polyline class="alt" points="' + b.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + a.join(" ") + '"/>');
      out.push(ln("muted", PXR(v.lf), YT, PXR(v.lf), YB));
      out.push('<circle class="dot" cx="' + f(PXR(v.lf)) + '" cy="' + f(PY(clip(m.thc))) + '" r="3.5"/>');
      out.push('<circle class="dot-a" cx="' + f(PXR(v.lf)) + '" cy="' + f(PY(clip(m.ths))) + '" r="3.5"/>');
      out.push(ln("axis", XR0, YB, XR1, YB), ln("axis", XR0, YB, XR0, YT - 6));
      out.push(tx("lab", XR0 + 4, YT - 10, it("θ"), "start"));
      out.push(tx("num", XR1, YB + 28, it("Dt") + "/" + it("R") + "²", "end"));
      // the legend
      out.push(ln("path", 290, 12, 306, 12), tx("num", 310, 15.5, vi ? "tâm" : "centre", "start"));
      out.push(ln("alt", 350, 12, 366, 12), tx("num", 370, 15.5, vi ? "bề mặt" : "surface", "start"));
      if (lump) out.push(ln("ref", 414, 12, 430, 12), tx("num", 434, 15.5, "Newton", "start"));
      return out.join("");
    },
  };
})());
