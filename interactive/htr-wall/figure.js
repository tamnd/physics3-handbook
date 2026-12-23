/* T1, chapter 5, fig:htr-wall. A brick wall with glass wool outside, between a room at 20 °C and the outdoor air at To.
   The resistances of one square metre add (eq:htr-series): the air indoors 0.13, the brick, the glass wool and the air
   outdoors 0.04 m²·K/W. The accent line is the temperature from the room to the outdoor air. The air layers are drawn
   1.5 cm thick, as in the still program figs/T1/t1-05-wall.py, which shows the walls with 0 and with 10 cm of wool. */
phbFigure("htr-wall", (function () {
  var KB = 0.72, KW = 0.038, RI = 0.13, RO = 0.04, TI = 20, AIR = 1.5;
  var W = 380, H = 224, GX0 = 40, GX1 = 368, YB = 196, YT = 24, XLO = -8, XHI = 86, TLO = -25, THI = 50;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function box(c, x0, x1) {
    return '<rect class="' + c + '" x="' + f(x0) + '" y="' + f(YT) + '" width="' + f(x1 - x0) + '" height="' +
      f(YB - YT) + '"/>';
  }
  function X(x) { return GX0 + (GX1 - GX0) * (x - XLO) / (XHI - XLO); }
  function Y(T) { return YB - (YB - YT) * (T - TLO) / (THI - TLO); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var rb = v.brick / 100 / KB, rw = v.wool / 100 / KW, R = RI + rb + rw + RO, q = (TI - v.To) / R, say;
      if (v.To === TI) say = "level";
      else if (v.To > TI) say = "summer";
      else if (v.wool === 0) say = "bare";
      else if (rw / R > 0.5) say = "wool";
      else say = "thin";
      return { q: q, ts: TI - q * RI, tb: TI - q * (RI + rb), tw: v.To + q * RO,
        part: 100 * (RI + rb + RO) / R, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var x1 = AIR, x2 = x1 + v.brick, x3 = x2 + v.wool, x4 = x3 + AIR, pts;
      out.push(box("ground", X(x1), X(x2)));
      if (v.wool > 0) out.push(box("soft", X(x2), X(x3)));
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 8));
      for (k = -20; k <= 40; k += 10) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 12, '<tspan class="it">T</tspan> (°C)', "start"));
      out.push(tx("lab", X((x1 + x2) / 2), YB + 16, vi ? "gạch" : "brick"));
      if (v.wool > 3) out.push(tx("lab", X((x2 + x3) / 2), YB + 16, vi ? "bông" : "wool"));
      pts = [[XLO, TI], [0, TI], [x1, m.ts], [x2, m.tb], [x3, m.tw], [x4, v.To], [XHI, v.To]];
      out.push('<polyline class="path" points="' + pts.map(function (p) { return f(X(p[0])) + "," + f(Y(p[1])); }).join(" ") +
        '"/>');
      out.push('<circle class="dot-a" cx="' + f(X(x1)) + '" cy="' + f(Y(m.ts)) + '" r="3.2"/>');
      out.push(tx("lab", GX1, Y(v.To) - 7, (vi ? "ngoài trời " : "outdoors ") + t.num(v.To, 0) + " °C", "end"));
      return out.join("");
    },
  };
})());
