/* A1, chapter 6, fig:dst-velocity-triangle. The space velocity of a star from its proper motion, its distance and its
   radial velocity, as figs/A1/a1-06-velocity-triangle.py. The reader sets the proper motion mu in arcseconds a year,
   the distance d in parsecs and the radial velocity v_r in km/s. The tangential velocity is v_t = 4.74 mu d
   (eq:dst-tangential), with 4.7405 km/s the au a Julian year (K_TAN of figs/A1/_a1_06.py), the space velocity is
   v = sqrt(v_r^2 + v_t^2) (eq:dst-space-velocity), and its angle from the line of sight is theta with
   tan theta = v_t/|v_r|, measured away from the Sun for a star that moves away and towards the Sun for one that comes
   closer (sec:dst-motions). The Sun is at the lower left and the line of sight runs up to the right as in the still.
   The arrows v_r (along the line of sight, back towards the Sun when v_r < 0), v_t (across it) and v (accent) are to
   scale, with the scale bar at the lower right: the longer of v_r and v_t fills the length of the bar, which is the
   next 1, 2 or 5 times a power of ten in km/s. The distance d and the angle mu are not to scale. When one part is zero,
   the other is the space velocity and is drawn in accent; a star at rest has no arrows and no angle theta (the model
   gives 0). At the start values, mu = 0.844 arcseconds a year at 10 pc and
   v_r = 30 km/s, v_t is 40.0 km/s, so the triangle is the 3, 4, 5 triangle of the still, with theta = 53 degrees. */
phbFigure("dst-space-velocity", (function () {
  var W = 600, H = 300, D = Math.PI / 180;
  var K_TAN = 149597870.7 / 31557600;                    // km/s for 1 au a Julian year (der:dst-tangential)
  var AL = Math.atan2(0.9, 4.6);                         // the slope of the line of sight in the still
  var U = [Math.cos(AL), -Math.sin(AL)], N = [-Math.sin(AL), -Math.cos(AL)];   // along and across (up), page axes
  var S = [48, 236], DS = 300, LEN = 125;                // the Sun, the distance to the star in px, the scale bar in px
  var P = [S[0] + DS * U[0], S[1] + DS * U[1]];          // the star

  function f2(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f2(x1) + '" y1="' + f2(y1) + '" x2="' + f2(x2) + '" y2="' + f2(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, a, b) {
    var n = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / n, uy = (b[1] - a[1]) / n;
    var h = 7, w = 3.4, bx = b[0] - ux * h, by = b[1] - uy * h;
    return ln(c, a[0], a[1], bx, by) + '<polygon class="' + c + ' head" points="' + f2(b[0]) + "," + f2(b[1]) + " " +
      f2(bx - uy * w) + "," + f2(by + ux * w) + " " + f2(bx + uy * w) + "," + f2(by - ux * w) + '"/>';
  }
  function at(p, a, e, b, g) { return [p[0] + a * e[0] + b * g[0], p[1] + a * e[1] + b * g[1]]; }
  function sub(s, i) { return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + "</tspan>"; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // a circular arc about c of radius r from the direction a1 to a2 (radians, page axes)
  function arc(c, r, a1, a2) {
    var big = Math.abs(a2 - a1) > Math.PI ? 1 : 0, sw = a2 > a1 ? 1 : 0;
    return '<path class="muted" d="M ' + f2(c[0] + r * Math.cos(a1)) + " " + f2(c[1] + r * Math.sin(a1)) + " A " + r +
      " " + r + " 0 " + big + " " + sw + " " + f2(c[0] + r * Math.cos(a2)) + " " + f2(c[1] + r * Math.sin(a2)) + '"/>';
  }
  // the next 1, 2 or 5 times a power of ten at or above x
  function nice(x) {
    var e = Math.pow(10, Math.floor(Math.log10(x))), k = x / e;
    return (k <= 1 + 1e-12 ? 1 : k <= 2 + 1e-12 ? 2 : k <= 5 + 1e-12 ? 5 : 10) * e;
  }
  // a number with at most n decimals and no trailing zeros, with the minus sign and the decimal mark of the page
  function num(x, n, comma) {
    var s = String(parseFloat(Math.abs(x).toFixed(n)));
    if (comma) s = s.replace(".", ",");
    return (x < 0 ? "−" : "") + s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var vt = K_TAN * v.mu * v.d, v3 = Math.hypot(v.vr, vt);
      var say = v3 === 0 ? "rest" : v.vr === 0 ? "across" : vt === 0 ? "radial" : v.vr > 0 ? "away" : "towards";
      return {
        vt: vt, v: v3, theta: Math.atan2(vt, Math.abs(v.vr)) / D, say: say,
        mu_en: num(v.mu, 4, false), mu_vi: num(v.mu, 4, true), d_en: num(v.d, 3, false), d_vi: num(v.d, 3, true),
        vr_en: num(v.vr, 2, false), vr_vi: num(v.vr, 2, true),
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the line of sight, the Sun, the star, d and the angle mu (not to scale)
      var end = at(P, 175, U, 0, N);
      out.push(ln("ref", S[0], S[1], end[0], end[1]));
      out.push(tx("num", end[0], end[1] + 16, vi ? "đường ngắm" : "line of sight", "end"));
      var q = at(P, 0, U, 62, N), aU = Math.atan2(U[1], U[0]), aQ = Math.atan2(q[1] - S[1], q[0] - S[0]);
      out.push(ln("muted", S[0], S[1], q[0], q[1]), arc(S, 78, aQ, aU));
      var am = (aU + aQ) / 2;
      out.push(tx("lab", S[0] + 90 * Math.cos(am), S[1] + 90 * Math.sin(am) + 4, it("μ")));
      var mid = at(S, DS / 2, U, -12, N);
      out.push(tx("lab", mid[0], mid[1] + 4, it("d")));
      out.push('<circle class="sun" cx="' + f2(S[0]) + '" cy="' + f2(S[1]) + '" r="7"/>');
      out.push(tx("lab", S[0], S[1] + 24, vi ? "Mặt Trời" : "Sun"));
      out.push(tx("num", 14, H - 10, vi ? "d và μ không theo tỉ lệ" : "d and μ not to scale", "start"));

      // the arrows, to scale
      var big = Math.max(Math.abs(v.vr), m.vt), bar = big > 0 ? nice(big) : 1, s = LEN / bar;
      var sg = v.vr > 0 ? 1 : v.vr < 0 ? -1 : 0, lr = s * Math.abs(v.vr), lt = s * m.vt;
      var pr = at(P, sg * lr, U, 0, N), pt = at(P, 0, U, lt, N), pv = at(P, sg * lr, U, lt, N);
      if (lr > 0 && lt > 0) {
        out.push(ln("ref", pr[0], pr[1], pv[0], pv[1]), ln("ref", pt[0], pt[1], pv[0], pv[1]));
        // the right angle between v_r and v_t at the star
        var c1 = at(P, sg * 8, U, 0, N), c2 = at(P, sg * 8, U, 8, N), c3 = at(P, 0, U, 8, N);
        out.push('<polyline class="muted" points="' + [c1, c2, c3].map(function (c) { return f2(c[0]) + "," + f2(c[1]); }).join(" ") + '"/>');
        // the angle theta between v and the line of sight, away from the Sun or towards it
        var a1 = Math.atan2(sg * U[1], sg * U[0]), a2 = Math.atan2(pv[1] - P[1], pv[0] - P[0]);
        if (a2 - a1 > Math.PI) a2 -= 2 * Math.PI;
        if (a1 - a2 > Math.PI) a2 += 2 * Math.PI;
        var rr = Math.min(24, 0.6 * Math.hypot(pv[0] - P[0], pv[1] - P[1]));
        if (rr >= 10 && Math.abs(a2 - a1) > 4 * D) {
          out.push(arc(P, rr, Math.min(a1, a2), Math.max(a1, a2)));
          var ab = (a1 + a2) / 2;
          out.push(tx("lab", P[0] + (rr + 10) * Math.cos(ab), P[1] + (rr + 10) * Math.sin(ab) + 4, it("θ")));
        }
      }
      // with one part zero, that part is the space velocity, in accent
      var one = !(lr > 0 && lt > 0), cl = one ? "force" : "vel", eq = one ? it("v") + " = " : "";
      if (lr > 0) {
        out.push(arrow(cl, P, pr));
        var lrp = at(P, sg * lr / 2, U, -14, N);
        out.push(tx(one ? "lab a" : "lab", lrp[0], lrp[1] + 4, eq + sub("v", "r")));
      }
      if (lt > 0) {
        out.push(arrow(cl, P, pt));
        var ltp = at(P, (sg > 0 ? -1 : 1) * 16, U, lt / 2, N);
        out.push(tx(one ? "lab a" : "lab", ltp[0], ltp[1] + 4, eq + sub("v", "t"), sg > 0 ? "end" : "start"));
      }
      if (lr > 0 && lt > 0) {
        out.push(arrow("force", P, pv));
        var L = Math.hypot(pv[0] - P[0], pv[1] - P[1]);
        out.push(tx("lab a", pv[0] + 12 * (pv[0] - P[0]) / L, pv[1] + 12 * (pv[1] - P[1]) / L + 4, it("v")));
      }
      out.push('<circle class="dot" cx="' + f2(P[0]) + '" cy="' + f2(P[1]) + '" r="3"/>');
      out.push(tx("lab", P[0] + (sg < 0 ? 8 : -8), P[1] + 18, vi ? "sao" : "star", sg < 0 ? "start" : "end"));

      // the scale bar of the arrows
      var bx = W - 20 - LEN, by = H - 22;
      out.push(ln("axis", bx, by, bx + LEN, by), ln("tick", bx, by - 4, bx, by + 4), ln("tick", bx + LEN, by - 4, bx + LEN, by + 4));
      out.push(tx("num", bx + LEN / 2, by - 7, t.num(bar, Math.max(0, -Math.floor(Math.log10(bar) + 1e-9))) + " km/s"));
      return out.join("");
    },
  };
})());
