/* T1, chapter 4, fig:cal-mixture. A block of mass mb and specific heat capacity c at 100 °C in water of mass mw at
   20 °C, with no heat lost. The final temperature is Tf = (C_b 100 + C_w 20)/(C_b + C_w) (eq:cal-mixture), with
   C_b = mb c and C_w = mw 4186 J/K. Both bodies relax to Tf along exponentials with one time constant, as in the
   still program figs/T1/t1-04-mixture.py; the time scale is a sketch, so the time axis has no numbers. At the start
   values (copper, 1 kg in 1 kg) it is panel (a); c = 897 is panel (b). */
phbFigure("cal-mixture", (function () {
  var CW = 4186, TB = 100, TW = 20;
  var W = 380, H = 232, GX0 = 40, GX1 = 360, YB = 196, YT = 26;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function X(u) { return GX0 + (GX1 - GX0) * u / 5; }       // u = time over the time constant, 0 to 5
  function Y(T) { return YB - (YB - YT) * T / 110; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var cb = v.mb * v.c, cw = v.mw * CW, tf = (cb * TB + cw * TW) / (cb + cw);
      return { tf: tf, q: cb * (TB - tf) / 1000, ratio: cb / cw, say: cb < cw ? "water-wins" : "block-wins" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, u, e, pb = [], pw = [];
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 0; k <= 100; k += 20) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 14, it("T") + " (°C)", "start"));
      out.push(tx("lab", GX1, YB + 18, (vi ? "thời gian " : "time ") + it("t"), "end"));
      out.push(ln("ref", GX0, Y(m.tf), GX1, Y(m.tf)));
      for (k = 0; k <= 120; k++) {
        u = 5 * k / 120; e = Math.exp(-u);
        pb.push(f(X(u)) + "," + f(Y(m.tf + (TB - m.tf) * e)));
        pw.push(f(X(u)) + "," + f(Y(m.tf - (m.tf - TW) * e)));
      }
      out.push('<polyline class="line" points="' + pb.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + pw.join(" ") + '"/>');
      out.push(tx("lab", X(0.25), Y(TB) - 6, vi ? "vật" : "block", "start"));
      out.push(tx("lab a", X(0.25), Y(TW) + 16, vi ? "nước" : "water", "start"));
      out.push(tx("lab", GX1, Y(m.tf) - 6, it("T") + sub("f") + " = " + t.num(m.tf, 1) + " °C", "end"));
      return out.join("");
    },
  };
})());
