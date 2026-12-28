/* R1, chapter 5, fig:std-barn. The pole and the barn of ex:std-barn on the diagram of the barn, in metres, as panel (a)
   of figs/R1/r1-05-barn.py. The barn rests in S with its front door at x = 0 and its back door at x = 6; the pole,
   10 m long in its own frame S', moves at beta c and is 10/gamma long in S. Its rear end passes the front door at
   ct = 0, so its world line x = beta ct is the ct' axis, and the shaded strip is the pole. The farmer shuts both doors
   at ct = 0: F = (0, 0) and B = (6, 0). The x' axis ct = beta x passes through F; the dashed line through B parallel
   to it is the line of one time of S' through B, which by eq:lrt-boost has ct'_B = -6 beta gamma, so in S' the back
   door shuts 6 beta gamma metres of light time before the front door. Both axes use one scale, 20 px per metre, so
   that light runs at 45 degrees. The start value is the speed of the example, 0.8c, where the pole is exactly 6 m
   long in S and B comes 8 m (26.7 ns) before F in S'. */
phbFigure("std-barn", (function () {
  var W = 470, H = 290;
  var X0 = 50, Y0 = 150, K = 20;                             // the origin in px, and px per metre
  var XL = -2, XR = 13, YB = -5.5, YT = 6;                   // the window of the diagram, in metres
  var LP = 10, LB = 6, C = 0.299792458;                      // the pole and the barn at rest, and c in m/ns
  var WORDS = {
    en: { at: "Pole at ", rest: "Pole at rest", inS: "In S:", inSp: "In S′:", pole: "pole ", barn: "barn ",
      before: "B before F by", once: "B and F at once", fits: "fits", exact: "fits exactly", nofit: "does not fit",
      front: "front", back: "back", word: "pole" },
    vi: { at: "Sào ở ", rest: "Sào đứng yên", inS: "Trong S:", inSp: "Trong S′:", pole: "sào ", barn: "nhà kho ",
      before: "B trước F", once: "B và F cùng lúc", fits: "vừa", exact: "vừa khít", nofit: "không vừa",
      front: "cửa trước", back: "cửa sau", word: "sào" },
  };
  function f(x) { return Number(x).toFixed(2); }
  function px(x) { return X0 + K * x; }
  function py(ct) { return Y0 - K * ct; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function arrow(c, h, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function clip(p, d) {                                     // the range of s for which p + s d is in the window
    var lo = -1e9, hi = 1e9, i, mn = [XL, YB], mx = [XR, YT];
    for (i = 0; i < 2; i++) {
      if (Math.abs(d[i]) < 1e-12) {
        if (p[i] < mn[i] || p[i] > mx[i]) { return null; }
      } else {
        var s1 = (mn[i] - p[i]) / d[i], s2 = (mx[i] - p[i]) / d[i];
        lo = Math.max(lo, Math.min(s1, s2));
        hi = Math.min(hi, Math.max(s1, s2));
      }
    }
    return lo < hi ? [lo, hi] : null;
  }
  function full(c, p, d) {                                  // the whole line through p along d, inside the window
    var r = clip(p, d);
    if (!r) { return ""; }
    return ln(c, px(p[0] + r[0] * d[0]), py(p[1] + r[0] * d[1]), px(p[0] + r[1] * d[0]), py(p[1] + r[1] * d[1]));
  }
  function strip(b, l) {                                    // the pole, beta ct <= x <= beta ct + l, cut to the window
    var poly = [[b * YB, YB], [b * YB + l, YB], [b * YT + l, YT], [b * YT, YT]];
    var edges = [[0, XL, 1], [0, XR, -1]], e, k, out, a, q, ia, iq;
    for (e = 0; e < edges.length; e++) {
      var ax = edges[e][0], v = edges[e][1], sg = edges[e][2];
      out = [];
      for (k = 0; k < poly.length; k++) {
        a = poly[k]; q = poly[(k + 1) % poly.length];
        ia = sg * (a[ax] - v) >= 0; iq = sg * (q[ax] - v) >= 0;
        if (ia) { out.push(a); }
        if (ia !== iq) {
          var s = (v - a[ax]) / (q[ax] - a[ax]);
          out.push([a[0] + s * (q[0] - a[0]), a[1] + s * (q[1] - a[1])]);
        }
      }
      poly = out;
      if (!poly.length) { return ""; }
    }
    return '<polygon class="fill-soft" points="' + poly.map(function (p) { return f(px(p[0])) + "," + f(py(p[1])); })
      .join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b), lc = LP / g, dct = LB * b * g;
      return {
        gamma: g, Lc: lc, Lb: LB / g, dct: dct, dns: dct / C,
        say: b === 0 ? "rest" : (Math.abs(lc - LB) < 1e-6 ? "exact" : (lc < LB ? "fits" : "nofit")),
      };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang === "vi" ? "vi" : "en"], out = [], k, b = v.beta, lc = m.Lc;
      var n = function (x, d) {                               // a true minus, and no minus before a zero
        var s = t.num(x, d);
        return /[1-9]/.test(s) ? s.replace("-", "\u2212") : s.replace("-", "");
      };
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(strip(b, lc));
      out.push(full("ref", [0, 0], [1, 1]), full("ref", [0, 0], [-1, 1]));
      out.push(arrow("axis", "fill-ink", px(XL), py(0), px(XR) + 4, py(0)));
      out.push(arrow("axis", "fill-ink", px(0), py(YB), px(0), py(YT) - 4));
      out.push(tx("lab", px(XR) + 4, py(0) + 16, it("x"), "middle"));
      out.push(tx("lab", px(0) - 6, py(YT) + 12, it("ct"), "end"));
      for (k = 2; k <= 12; k += 2) {
        out.push(ln("tick", px(k), py(0), px(k), py(0) + 4));
        if (k !== LB) { out.push(tx("num", px(k), py(0) + 15, n(k, 0))); }
      }
      for (k = -4; k <= 4; k += 2) {
        if (k) { out.push(ln("tick", px(0) - 4, py(k), px(0), py(k)), tx("num", px(0) - 7, py(k) + 3.5, n(k, 0), "end")); }
      }
      // the doors, at rest in S
      out.push(ln("vel", px(0), py(YB), px(0), py(YT)), ln("vel", px(LB), py(YB), px(LB), py(YT)));
      out.push(tx("lab", px(0), py(YT) - 8, w.front), tx("lab", px(LB), py(YT) - 8, w.back));
      // the ends of the pole, the x' axis through F and the line of one time of S' through B
      out.push(full("path", [0, 0], [b, 1]), full("path", [lc, 0], [b, 1]));
      out.push(full("alt", [LB, 0], [1, b]));
      var rx = clip([0, 0], [1, b]);
      out.push(full("path", [0, 0], [1, b]));
      var ex = px(rx[1]), ey = py(b * rx[1]);
      out.push(b * rx[1] > YT - 1e-9 ? tx("lab a", ex + 6, ey + 12, it("x") + "′", "start")
        : tx("lab a", ex, ey - 8, it("x") + "′", "end"));
      out.push(tx("lab a", px(b * 5 + lc) + 6, py(5) + 4, w.word, "start"));
      // the shuttings
      out.push(circ("dot", px(0), py(0), 3.5), tx("lab", px(0) - 7, py(0) + 15, it("F"), "end"));
      out.push(circ("dot", px(LB), py(0), 3.5), tx("lab", px(LB) + 5, py(0) + 15, it("B"), "start"));
      // the numbers at the right
      var xr = 336, st = m.say === "exact" ? w.exact : (m.say === "fits" ? w.fits : w.nofit);
      out.push(tx("lab a", xr, 40, b === 0 ? w.rest : w.at + n(b, 2) + it("c"), "start"));
      out.push(tx("lab", xr, 66, w.inS, "start"));
      out.push(tx("lab", xr + 10, 83, w.pole + n(lc, 2) + " m", "start"));
      out.push(tx("lab", xr + 10, 100, w.barn + n(LB, 2) + " m", "start"));
      out.push(tx("lab", xr, 126, w.inSp, "start"));
      out.push(tx("lab", xr + 10, 143, w.pole + n(LP, 2) + " m", "start"));
      out.push(tx("lab", xr + 10, 160, w.barn + n(m.Lb, 2) + " m", "start"));
      if (b === 0) {
        out.push(tx("lab", xr, 186, w.once, "start"));
      } else {
        out.push(tx("lab", xr, 186, w.before, "start"));
        out.push(tx("lab", xr + 10, 203, n(m.dct, 2) + " m = " + n(m.dns, 1) + " ns", "start"));
      }
      out.push(tx("lab a", xr, 229, st, "start"));
      return out.join("");
    },
  };
})());
