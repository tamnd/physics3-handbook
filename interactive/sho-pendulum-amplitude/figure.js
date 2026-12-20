/* M2, chapter 1, fig:sho-pendulum-amplitude. A pendulum of length L = 1.000 m (ex:sho-pendulum-60) let go from rest
   at the amplitude theta0. Its small-angle period is T0 = 2 pi sqrt(L/g) = 2.006 s, and its exact period is
   T = T0/agm(1, cos(theta0/2)), the value of @eq:period-integral (period_factor of figs/M2/_m2_01.py). The series
   @eq:sho-pendulum-correction gives T/T0 = 1 + theta0^2/16. Top left: the pendulum at +theta0 in the accent and at
   -theta0 in grey, with the arc of the swing. Top right: T/T0 against theta0 from 0 to 150 degrees, as in panel (a) of
   figs/M2/m2-01-pendulum-amplitude.py: the exact curve in the accent, the series dashed and the small-angle value 1 as
   a grey dashed line, with the live amplitude marked. Bottom: the bars of T0 (grey) and T (accent) side by side. */
phbFigure("sho-pendulum-amplitude", (function () {
  var W = 340, H = 204, D = Math.PI / 180;
  var G = 9.80665, LEN = 1.0, T0 = 2 * Math.PI * Math.sqrt(LEN / G);
  var PX = 66, PY = 78, LP = 56;                       // the pivot and the length of the pendulum in px
  var X0 = 170, X1 = 272, YB = 128, YS = 120;          // the plot: theta0 0..150 over X0..X1, T/T0 0.9 at YB, px per 1
  var BX = 30, BS = 55, B0 = 165, B1 = 185, BH = 10;   // the bars: left end, px per s, the two rows, the height

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>';
  }
  function IT(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function SUB(s) { return '<tspan class="sub" dy="3">' + s + "</tspan>"; }
  function agm(a, b) {
    for (var k = 0; k < 40 && Math.abs(a - b) > 1e-15 * a; k++) { var c = (a + b) / 2; b = Math.sqrt(a * b); a = c; }
    return a;
  }
  function exact(d) { return 1 / agm(1, Math.cos(d * D / 2)); }
  function series(d) { var r = d * D; return 1 + r * r / 16; }
  function XG(d) { return X0 + (X1 - X0) * d / 150; }
  function YG(r) { return YB - YS * (r - 0.9); }
  function curve(c, g) {
    var pts = [], d;
    for (d = 0; d <= 150; d += 2) pts.push(f(XG(d)) + "," + f(YG(g(d))));
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function bob(th) { return [PX + LP * Math.sin(th * D), PY + LP * Math.cos(th * D)]; }
  function arc(c, r, a1, a2) {
    var pts = [], n = Math.max(2, Math.ceil(Math.abs(a2 - a1) / 3)), k;
    for (k = 0; k <= n; k++) {
      var a = (a1 + (a2 - a1) * k / n) * D;
      pts.push(f(PX + r * Math.sin(a)) + "," + f(PY + r * Math.cos(a)));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var fx = exact(v.th0), fs = series(v.th0);
      var say = v.th0 === 0 ? "flat" : v.th0 <= 14 ? "small" : v.th0 <= 60 ? "series" : "large";
      return { T0: T0, T: T0 * fx, f: fx, ser: fs, pct: Math.round(100 * (fx - 1)), say: say };
    },
    draw: function (v, m, t) {
      var out = [rect("bg", 0, 0, W, H)], k, th = v.th0;
      // the pendulum: the rest line, the arc of the swing, the grey end at -theta0 and the live end at +theta0
      out.push(ln("ref", PX, PY, PX, PY + LP + 10));
      if (th > 0) out.push(arc("muted", LP, -th, th));
      var pm = bob(-th), pp = bob(th);
      if (th > 0) out.push(ln("muted", PX, PY, pm[0], pm[1]), circ("muted", pm[0], pm[1], 5));
      out.push(ln("path", PX, PY, pp[0], pp[1]), circ("dot-a", pp[0], pp[1], 5.5), circ("dot", PX, PY, 2.5));
      if (th > 0) {
        out.push(arc("line", 20, 0, th));
        var lab = IT("θ") + SUB("0");
        if (th >= 40) {
          var a = th / 2 * D;
          out.push(tx("lab", PX + 32 * Math.sin(a), PY + 32 * Math.cos(a) + 4, lab));
        } else {
          out.push(tx("lab", PX + 36 * Math.sin(th * D) + 6, PY + 36 * Math.cos(th * D) + 4, lab, "start"));
        }
      }
      out.push(tx("lab", PX, PY + LP + 22, IT("L") + " = " + t.num(LEN, 3) + " m"));
      // the plot of T/T0 against theta0
      for (k = 1; k <= 1.8001; k += 0.2) {
        out.push(ln("grid", X0, YG(k), X1, YG(k)),
          tx("num", X0 - 4, YG(k) + 3.5, k < 1.01 ? "1" : t.num(k, 1), "end"));
      }
      for (k = 30; k <= 150; k += 30) out.push(ln("grid", XG(k), YB, XG(k), YG(1.8)));
      [0, 60, 120].forEach(function (d) { out.push(tx("num", XG(d), YB + 12, String(d))); });
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YG(1.8) - 4));
      out.push(tx("lab", X0 + 4, 12, IT("T") + "/" + IT("T") + SUB("0"), "start"));
      out.push(tx("lab", (X0 + X1) / 2, YB + 26, IT("θ") + SUB("0") + '<tspan dy="-3"> (°)</tspan>'));
      out.push(ln("ref", X0, YG(1), X1, YG(1)), curve("alt", series), curve("path", exact));
      var en = t.lang !== "vi";
      out.push(tx("lab", X1 + 8, YG(exact(150)) + 4, en ? "exact" : "chính xác", "start"));
      out.push(tx("lab", X1 + 8, YG(series(150)) + 4, en ? "series" : "chuỗi", "start"));
      out.push(tx("lab", X1 + 8, YG(1) + 4, en ? "small angle" : "góc nhỏ", "start"));
      out.push(ln("muted", XG(th), YB, XG(th), YG(1.8)));
      out.push(circ("muted", XG(th), YG(1), 2.4), circ("dot", XG(th), YG(m.ser), 2.6),
        circ("dot-a", XG(th), YG(m.f), 3.2));
      // the bars of T0 and T side by side, with the end of T0 dashed across both
      out.push(rect("fill-ink", BX, B0, BS * m.T0, BH), rect("fill-a", BX, B1, BS * m.T, BH));
      out.push(ln("axis", BX, B0 - 4, BX, B1 + BH + 4), ln("ref", BX + BS * m.T0, B0 - 4, BX + BS * m.T0, B1 + BH + 4));
      out.push(tx("lab", BX - 6, B0 + 8.5, IT("T") + SUB("0"), "end"), tx("lab", BX - 6, B1 + 8.5, IT("T"), "end"));
      out.push(tx("num", BX + BS * m.T0 + 5, B0 + 8.5, t.num(m.T0, 3) + " s", "start"),
        tx("num", BX + BS * m.T + 5, B1 + 8.5, t.num(m.T, 3) + " s", "start"));
      return out.join("");
    },
  };
})());
