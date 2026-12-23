/* E3, chapter 2, fig:rfr-huygens. Huygens' construction at the boundary of air and water, n = 1.333, as in the still
   picture, figs/E3/e3-02-huygens.py, whose coordinates this figure keeps: A at the origin, D at AD = 3 along the
   boundary, the ray at theta_1 from the normal, U1 = (sin theta_1, -cos theta_1). While B goes BD = AD sin theta_1 to
   D at the speed v1, the wavelet from A grows to AE = BD v2/v1 = BD n1/n2 (eq:rfr-huygens), and the new wavefront DE
   touches it at E, so sin theta_2 = AE/AD. The reader sets theta_1 and the side the light comes from: 0 from the air
   into the water (the still picture, with theta_1 = 50 degrees at the start), 1 from the water into the air, drawn
   upside down so that the water stays below. From the water, AE = 1.333 BD: at the critical angle, 48.6 degrees,
   AE = AD and the refracted ray grazes the surface; beyond it the wavelet is larger than AD, no line from D touches
   it, and the light is totally reflected (drawn as the reflected rays). */
phbFigure("rfr-snell", (function () {
  var NW = 1.333, AD = 3, S = 48, W = 300, H = 240, R = Math.PI / 180;
  var WORDS = { en: { air: "air", water: "water" }, vi: { air: "không khí", water: "nước" } };

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return (x + 1.6) * S; }
  function Y(y) { return (2.6 - y) * S; }
  function ln(c, p, q, extra) {
    return '<line class="' + c + '" x1="' + f(X(p[0])) + '" y1="' + f(Y(p[1])) + '" x2="' + f(X(q[0])) + '" y2="' +
      f(Y(q[1])) + '"' + (extra || "") + "/>";
  }
  function tx(c, p, s, dx, dy, anchor) {
    return '<text class="' + c + '" x="' + f(X(p[0]) + dx) + '" y="' + f(Y(p[1]) + dy) + '" text-anchor="' +
      (anchor || "middle") + '">' + s + "</text>";
  }
  function add(p, q, s) { return [p[0] + s * q[0], p[1] + s * q[1]]; }
  // a ray from p to q with an arrowhead at the fraction at of the way
  function ray(p, q, at) {
    var dx = X(q[0]) - X(p[0]), dy = Y(q[1]) - Y(p[1]), l = Math.sqrt(dx * dx + dy * dy);
    var out = ln("path", p, q, ' style="stroke-width:1.5px"');
    if (l < 14) return out;
    var ux = dx / l, uy = dy / l, cx = X(p[0]) + at * dx + 3.5 * ux, cy = Y(p[1]) + at * dy + 3.5 * uy;
    var pts = [[cx, cy], [cx - 7 * ux - 3 * uy, cy - 7 * uy + 3 * ux], [cx - 7 * ux + 3 * uy, cy - 7 * uy - 3 * ux]];
    return out + '<polygon class="fill-a" points="' + pts.map(function (z) { return f(z[0]) + "," + f(z[1]); }).join(" ") +
      '"/>';
  }
  // the mark of the angle at v between the directions toward p and q (the smaller way round), with a label
  function mark(v, p, q, r, label) {
    var a = Math.atan2(p[1] - v[1], p[0] - v[0]), b = Math.atan2(q[1] - v[1], q[0] - v[0]), d = b - a;
    while (d > Math.PI) d -= 2 * Math.PI;
    while (d < -Math.PI) d += 2 * Math.PI;
    if (Math.abs(d) < 3 * R) return "";
    var x0 = X(v[0]) + r * Math.cos(a), y0 = Y(v[1]) - r * Math.sin(a);
    var x1 = X(v[0]) + r * Math.cos(a + d), y1 = Y(v[1]) - r * Math.sin(a + d), c = a + d / 2;
    return '<path class="muted" d="M' + f(x0) + " " + f(y0) + " A" + r + " " + r + " 0 0 " + (d > 0 ? 0 : 1) + " " +
      f(x1) + " " + f(y1) + '"/>' + '<text class="lab" x="' + f(X(v[0]) + (r + 11) * Math.cos(c)) + '" y="' +
      f(Y(v[1]) - (r + 11) * Math.sin(c) + 4) + '" text-anchor="middle">' + label + "</text>";
  }
  function th(k) { return '<tspan class="it">θ</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200a</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n1 = v.side ? NW : 1, n2 = v.side ? 1 : NW, bd = Math.sin(v.th * R), ae = bd * n1 / n2;
      var tc = Math.asin(1 / NW) / R, th2 = ae <= 1 ? Math.asin(ae) / R : null;
      var say = !v.side ? "in" : Math.abs(v.th - tc) <= 0.05 ? "graze" : ae > 1 ? "total" : "out";
      return { th1: v.th, th2: th2, bd: bd, ae: ae, vr: n2 / n1, tc: tc, say: say };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var g = v.side ? -1 : 1, k;                                       // g = -1 turns the picture upside down
      var s1 = Math.sin(v.th * R), c1 = Math.cos(v.th * R), U1 = [s1, -g * c1];
      var A = [0, 0], D = [AD, 0], BD = AD * s1, B = add(D, U1, -BD), AE = AD * m.ae;
      // the water below, the boundary
      out.push('<rect class="fill-soft" x="' + f(X(-1.5)) + '" y="' + f(Y(0)) + '" width="' + f(6 * S) + '" height="' +
        f(2.3 * S) + '"/>');
      out.push(ln("line", [-1.5, 0], [4.5, 0], ' style="stroke-width:1px"'));
      // the wavelet from A, in the second material
      var arc = [];
      for (k = 0; k <= 90; k++) {
        var a = Math.PI * k / 90;
        arc.push(f(X(AE * Math.cos(a))) + "," + f(Y(-g * AE * Math.sin(a))));
      }
      out.push('<polyline class="ref" points="' + arc.join(" ") + '"/>');
      // the old wavefront AB and the incident rays through A and B
      out.push(ln("line", A, B));
      out.push(ray(add(A, U1, -1.4), A, 0.55), ray(add(B, U1, -1.4), D, 0.55));
      if (m.th2 !== null) {
        var s2 = Math.sin(m.th2 * R), c2 = Math.cos(m.th2 * R), U2 = [s2, -g * c2], E = add(A, U2, AE);
        out.push(ln("line", D, E), ln("muted", A, E, ' style="stroke-width:.6px"'));
        out.push(ray(A, add(A, U2, 2.0), 0.8), ray(D, add(D, U2, 1.4), 0.8));
        // the right angle at E between EA and ED
        if (AE > 0.25 && m.th2 < 89) {
          var e1 = [-U2[0], -U2[1]], e2 = [D[0] - E[0], D[1] - E[1]], l2 = Math.sqrt(e2[0] * e2[0] + e2[1] * e2[1]);
          e2 = [e2[0] / l2, e2[1] / l2];
          var q1 = add(E, e1, 0.16), q2 = add(add(E, e1, 0.16), e2, 0.16), q3 = add(E, e2, 0.16);
          out.push('<polyline class="muted" points="' + [q1, q2, q3].map(function (z) { return f(X(z[0])) + "," + f(Y(z[1])); }).join(" ") + '"/>');
        }
        out.push(mark(D, A, E, 30, th(2)));
        out.push(tx("lab", E, "E", 0, g > 0 ? 15 : -8));
      } else {
        // total reflection: the rays go back into the water at theta_1
        var U3 = [s1, g * c1];
        out.push(ray(A, add(A, U3, 1.4), 0.6), ray(D, add(D, U3, 1.4), 0.6));
      }
      out.push(mark(A, D, B, 26, th(1)));
      out.push('<circle class="dot" cx="' + f(X(A[0])) + '" cy="' + f(Y(A[1])) + '" r="2.2"/>');
      out.push('<circle class="dot" cx="' + f(X(D[0])) + '" cy="' + f(Y(D[1])) + '" r="2.2"/>');
      out.push(tx("lab", A, "A", -8, g > 0 ? 14 : -7, "end"));
      out.push(tx("lab", B, "B", 0, g > 0 ? -8 : 15));
      out.push(tx("lab", D, "D", 8, g > 0 ? -7 : 14, "start"));
      out.push(tx("lab", [4.4, 2.5], w.air, 0, 12, "end"));
      out.push(tx("lab", [4.4, 0], w.water, 0, 14, "end"));
      return out.join("");
    },
  };
})());
