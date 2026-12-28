/* R1, chapter 6, fig:twn-signals. The signals of each year on the diagram of the Earth, as figs/R1/r1-06-signals.py,
   for any speed and any distance. The traveller flies at beta c to a star D light years away and back, so the trip
   takes T = 2D/beta years at home and T/gamma for the traveller (eq:twn-trip). (a) The twin at home sends a signal at
   each year n; it runs along x = ct - n and meets the traveller on the outbound leg at ct = n/(1 - beta) if that is
   before the turn, else on the inbound leg at ct = (2D + n)/(1 + beta). (b) The traveller sends a signal at each of
   its years k; it reaches home at ct + x of the event of sending. The signals sent on the outbound leg arrive at
   home by D/beta + D, the reading at home when the light of the turn arrives. Both panels use one scale on both
   axes, chosen so that the whole trip fills the height. The start values are ex:twn-signals: 0.8c and 4 light years,
   1 + 9 signals for the traveller and 3 + 3 for the twin at home. */
phbFigure("twn-signals", (function () {
  var W = 510, H = 320;
  var XA = 66, XB = 322, Y0 = 255, HT = 190;                 // the two origins in px, and the height of the trip
  var STEPS = [0.5, 1, 2, 5, 10, 20];
  var EPS = 1e-9;
  var WORDS = {
    en: { x: " (light years)", ct: " (years)", earth: "Earth", trav: "traveller", a: "(a) signals from home",
      b: "(b) signals from the traveller", got: "received: " },
    vi: { x: " (năm ánh sáng)", ct: " (năm)", earth: "Trái Đất", trav: "người du hành", a: "(a) tín hiệu từ nhà",
      b: "(b) tín hiệu từ người du hành", got: "nhận được: " },
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function pl(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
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
  // the trip: the time T at home, gamma, the proper time of a leg and of the trip
  function trip(v) {
    var b = v.beta, d = v.D, g = 1 / Math.sqrt(1 - b * b), T = 2 * d / b;
    return { b: b, d: d, g: g, T: T, leg: T / 2 / g, tau: T / g };
  }
  // (a) the event (x, ct) at which the signal sent from home at the year n reaches the traveller
  function fromHome(p, n) {
    var ct = n / (1 - p.b);
    if (ct <= p.T / 2 + EPS) { return [p.b * ct, ct]; }
    ct = (2 * p.d + n) / (1 + p.b);
    return [2 * p.d - p.b * ct, ct];
  }
  // (b) the event (x, ct) at which the clock of the traveller reads k years
  function trav(p, k) {
    if (k <= p.leg + EPS) { return [p.b * p.g * k, p.g * k]; }
    return [p.d - p.b * p.g * (k - p.leg), p.T / 2 + p.g * (k - p.leg)];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = trip(v), kappa = Math.sqrt((1 + p.b) / (1 - p.b));
      var a1 = Math.floor(p.d * (1 - p.b) / p.b + EPS), at = Math.floor(p.T + EPS);
      var b1 = Math.floor(p.leg + EPS), bt = Math.floor(p.tau + EPS);
      return { kappa: kappa, home: p.T, tau: p.tau, seen: p.d / p.b + p.d, a1: a1, a2: at - a1, b1: b1, b2: bt - b1,
        say: p.tau < 1 ? "short" : p.b >= 0.9 ? "late" : "counts" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang === "vi" ? "vi" : "en"], out = [], k, p = trip(v), T = p.T, d = p.d;
      var n = function (x, dg) {                              // a true minus, and no minus before a zero
        var s = t.num(x, dg);
        return /[1-9]/.test(s) ? s.replace("-", "\u2212") : s.replace("-", "");
      };
      var K = HT / T;                                         // px per year and per light year
      var py = function (ct) { return Y0 - K * ct; };
      var st = STEPS.filter(function (s) { return T / s <= 6; })[0], dg = st < 1 ? 1 : 0;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [[XA, w.a, m.a1, m.a2], [XB, w.b, m.b1, m.b2]].forEach(function (q, side) {
        var X0 = q[0], px = function (x) { return X0 + K * x; };
        var xe = px(d) + 16, yt = py(T) - 14;
        out.push(tx("lab", X0 - 50, 18, q[1], "start"));
        out.push(arrow("axis", "fill-ink", X0 - 6, Y0, xe, Y0), arrow("axis", "fill-ink", X0, Y0 + 6, X0, yt));
        out.push(tx("lab", X0 + 6, yt + 8, it("ct") + w.ct, "start"));
        for (k = 1; k * st <= T + EPS; k++) {
          out.push(ln("tick", X0 - 4, py(k * st), X0, py(k * st)));
          out.push(tx("num", X0 - 7, py(k * st) + 3.5, n(k * st, dg), "end"));
        }
        for (k = 1; k * st <= d + EPS; k++) {
          out.push(ln("tick", px(k * st), Y0, px(k * st), Y0 + 4), tx("num", px(k * st), Y0 + 15, n(k * st, dg)));
        }
        out.push(tx("lab", X0 + 45, Y0 + 32, it("x") + w.x));
        out.push(tx("lab", X0 + 45, Y0 + 52, w.got + q[2] + " + " + q[3]));
        // the signals, dashed, under the world lines
        var dots = [], j, e;
        if (side === 0) {
          for (j = 1; j <= T + EPS; j++) {
            e = fromHome(p, j);
            if (e[1] - j > EPS) { out.push(ln("ref", X0, py(j), px(e[0]), py(e[1]))); }
            dots.push(circ("dot", X0, py(j), 2), circ("dot-a", px(e[0]), py(e[1]), 2.6));
          }
        } else {
          for (j = 1; j <= p.tau + EPS; j++) {
            e = trav(p, j);
            if (e[0] > EPS) { out.push(ln("ref", px(e[0]), py(e[1]), X0, py(e[1] + e[0]))); }
            dots.push(circ("dot-a", px(e[0]), py(e[1]), 2), circ("dot", X0, py(e[1] + e[0]), 2.6));
          }
        }
        out.push(ln("line", X0, Y0, X0, py(T)));
        out.push(pl("path", [[px(0), py(0)], [px(d), py(T / 2)], [px(0), py(T)]]));
        out.push(dots.join(""));
        out.push(circ("dot", X0, Y0, 3), circ("dot", X0, py(T), 3.5));
        out.push(tx("lab a", px(d) + 6, py(T / 2) + 4, w.trav, "start"));
        out.push(tx("lab", X0 - 8, py((Math.floor(T / 2 / st) + 0.5) * st) + 4, w.earth, "end"));
      });
      return out.join("");
    },
  };
})());
