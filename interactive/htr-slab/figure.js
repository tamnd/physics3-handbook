/* T1, chapter 5, fig:htr-slab-times. A slab at 20 °C; from t = 0 its left face is held at 40 °C and its right face at
   20 °C. The heat equation gives T = 40 - 20 x/d - sum 40/(n pi) sin(n pi x/d) exp(-n^2 pi^2 D t/d^2). The accent curve
   is the temperature at the time that the reader sets, the dashed line the steady state. At 0.5, 2, 6 and 24 h with
   22 cm of brick the curve is that of the still program figs/T1/t1-05-slab-times.py. */
phbFigure("htr-slab", (function () {
  // name in English and in Vietnamese, k in W/(m K), density in kg/m^3, specific heat capacity in J/(kg K)
  var MAT = [["copper", "đồng", 401, 8933, 385], ["stainless steel", "thép không gỉ", 14.9, 7900, 477],
    ["brick", "gạch", 0.72, 1920, 835], ["oak", "gỗ sồi", 0.17, 545, 2385],
    ["polystyrene foam", "xốp polystyren", 0.027, 55, 1210]];
  var W = 380, H = 226, GX0 = 42, GX1 = 368, YB = 190, YT = 26, LO = 18, HI = 42;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function temp(u, fo) {
    // u = x/d, fo = D t/d^2; the series needs few terms unless fo is small
    var n, e, s = 40 - 20 * u;
    if (fo === 0) return u === 0 ? 40 : 20;
    for (n = 1; n <= 400; n++) {
      e = Math.pow(n * Math.PI, 2) * fo;
      if (e > 40) break;
      s -= 40 / (n * Math.PI) * Math.sin(n * Math.PI * u) * Math.exp(-e);
    }
    return s;
  }
  function X(u) { return GX0 + (GX1 - GX0) * u; }
  function Y(T) { return YB - (YB - YT) * (T - LO) / (HI - LO); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = MAT[v.mat - 1], td = Math.pow(v.d / 100, 2) * m[3] * m[4] / m[2] / 3600, fo = v.h / td, say;
      if (v.h === 0) say = "start";
      else if (fo < 0.05) say = "skin";
      else say = fo < 0.4 ? "way" : "steady";
      return { mid: temp(0.5, fo), td: td, fo: fo, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var pts = [], k, step = v.d > 25 ? 10 : v.d > 12 ? 5 : v.d > 5 ? 2 : 1;
      out.push('<rect class="fill-grid" x="' + GX0 + '" y="' + YT + '" width="' + (GX1 - GX0) + '" height="' + (YB - YT) +
        '"/>');
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 8), ln("axis", GX1, YB, GX1, YT));
      for (k = 0; k <= v.d; k += step) {
        out.push(ln("tick", X(k / v.d), YB, X(k / v.d), YB + 4), tx("num", X(k / v.d), YB + 15, t.num(k, 0)));
      }
      for (k = 20; k <= 40; k += 5) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(ln("alt", X(0), Y(40), X(1), Y(20)));
      for (k = 0; k <= 180; k++) pts.push(f(X(k / 180)) + "," + f(Y(temp(k / 180, m.fo))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(X(0.5)) + '" cy="' + f(Y(m.mid)) + '" r="3.2"/>');
      out.push(tx("lab", GX0 - 6, YT - 13, '<tspan class="it">T</tspan> (°C)', "start"));
      out.push(tx("lab", GX1, YB + 30, '<tspan class="it">x</tspan> (cm)', "end"));
      out.push(tx("lab", GX1 - 8, YT + 16, MAT[v.mat - 1][vi], "end"));
      return out.join("");
    },
  };
})());
