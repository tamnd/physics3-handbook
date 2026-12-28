/* R1, chapter 7, fig:fvc-tracks. The track of a particle of one positive elementary charge in a bubble chamber 2 m
   long and 0.6 m high, as figs/R1/r1-07-tracks.py (b). The particle enters at the left, 0.5 m above the floor,
   heading along x; the field B points out of the page and bends the track clockwise on a circle of radius
   r = p/(0.2998 B), with p in GeV/c, B in tesla and r in metres (eq:fvc-track). The readout gives the sagitta over a
   chord of 1 m from the start, s = r - sqrt(r^2 - 1/4) (eq:fvc-sagitta). The dashed line is the path with no field.
   The start values are the positron of the lab: 0.46 GeV/c in 1.7 T, r = 0.90 m. */
phbFigure("fvc-track", (function () {
  var W = 480, H = 180;
  var X0 = 30, Y0 = 145, K = 200;                            // the lower left corner of the chamber in px, px per m
  var LONG = 2, HIGH = 0.6, Y_IN = 0.5;                      // the chamber and the height of the entry, in m
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function px(x) { return X0 + K * x; }
  function py(y) { return Y0 - K * y; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.p / (0.2998 * v.B), sag = 100 * (r - Math.sqrt(r * r - 0.25));
      var say = sag >= 10 ? "strong" : (sag < 1.6 ? "straight" : "bent");
      return { r: r, sag: sag, say: say };
    },
    draw: function (v, m, t) {
      var out = [], k, n = function (x, d) { return t.num(x, d); };    // every number here is positive
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the chamber, with a scale in metres under it
      out.push(ln("line", px(0), py(0), px(LONG), py(0)), ln("line", px(LONG), py(0), px(LONG), py(HIGH)),
        ln("line", px(LONG), py(HIGH), px(0), py(HIGH)), ln("line", px(0), py(HIGH), px(0), py(0)));
      for (k = 0; k <= 4; k++) { out.push(ln("tick", px(k / 2), py(0), px(k / 2), py(0) + 4)); }
      for (k = 0; k <= 2; k++) { out.push(tx("num", px(k), py(0) + 16, n(k, 0))); }
      out.push(tx("lab", px(LONG) + 8, py(0) + 4, it("x") + " (m)", "start"));
      // the path with no field, and the track: the circle of radius r about (0, Y_IN - r), cut at the walls
      out.push(ln("ref", px(0), py(Y_IN), px(LONG), py(Y_IN)));
      var pts = [], x, y, xe = Math.min(LONG, m.r);
      for (k = 0; k <= 200; k++) {
        x = xe * k / 200;
        y = Y_IN - m.r + Math.sqrt(Math.max(0, m.r * m.r - x * x));
        if (y < 0) {                                          // end on the floor, where the circle meets y = 0
          x = Math.sqrt(m.r * m.r - (m.r - Y_IN) * (m.r - Y_IN));
          pts.push(f(px(x)) + "," + f(py(0)));
          break;
        }
        pts.push(f(px(x)) + "," + f(py(y)));
      }
      out.push('<polyline class="path" fill="none" points="' + pts.join(" ") + '"/>');
      // the field, above the chamber
      out.push(tx("lab", px(0), py(HIGH) - 8, it("B") + " = " + n(v.B, 1) + " T" +
        (t.lang === "vi" ? ", hướng ra khỏi trang" : ", out of the page"), "start"));
      return out.join("");
    },
  };
})());
