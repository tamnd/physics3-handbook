/* B1, chapter 4, fig:bdy-day-power. The model day of figs/B1/b1-04-day-power.py: P_m = n x 1.162 W/kg x m (eq:bdy-met)
   for sleep 1.0, sit 1.0, stand 1.3, clean 2.5, walk 3.8 and cycle 6.8 MET. Sleep 8 h, stand 3 h and clean 1.5 h are
   fixed; the reader sets the hours of walking and cycling and the mass, and sitting fills the rest of the 24 hours.
   Each bar is as wide as its hours and as high as its power, so its area is its energy. The dashed line is the mean
   power of the day, eq:bdy-mean-power. A name that does not fit across its bar is turned upright, and a bar
   narrower than 9 px has no name. The power axis runs to 800 W, so that the cycling of a person of 100 kg fits. */
phbFigure("bdy-day-power", (function () {
  var WPM = 1.162, MET = [1.0, 1.0, 1.3, 2.5, 3.8, 6.8];
  var NAME = { en: ["sleep", "sit", "stand", "clean", "walk", "cycle"],
    vi: ["ngủ", "ngồi", "đứng", "dọn dẹp", "đi bộ", "đạp xe"] };
  var W = 360, H = 220, X0 = 44, X1 = 344, YB = 186, YT = 16, PMAX = 800;
  function PX(h) { return X0 + (X1 - X0) * h / 24; }
  function PY(p) { return YB - (YB - YT) * p / PMAX; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function hours(v) { return [8, 11.5 - v.walk - v.cyc, 3, 1.5, v.walk, v.cyc]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = hours(v), e = 0, k;
      for (k = 0; k < 6; k++) e += MET[k] * WPM * v.m * h[k];
      var mean = e / 24, kcal = Math.round(mean * 86400 / 4184 / 10) * 10;
      var say = Math.abs(mean - 96.9) <= 3 ? "near" : mean > 96.9 ? "above" : "below";
      return { mean: mean, kcal: kcal, p1: WPM * v.m, meanr: Math.round(mean), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var names = NAME[t.lang === "vi" ? "vi" : "en"], h = hours(v), x = 0;
      for (k = 0; k <= PMAX; k += 200) {
        if (k > 0) out.push(ln("grid", X0, PY(k), X1, PY(k)));
        out.push(tx("num", X0 - 4, PY(k) + 3.5, String(k), "end"));
      }
      for (k = 0; k <= 24; k += 6) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 3), tx("num", PX(k), YB + 13, String(k)));
      }
      for (k = 0; k < 6; k++) {
        var p = MET[k] * WPM * v.m;
        if (h[k] > 0) {
          out.push('<rect class="fill-soft" x="' + f(PX(x)) + '" y="' + f(PY(p)) + '" width="' + f(PX(x + h[k]) - PX(x)) +
            '" height="' + f(YB - PY(p)) + '"/>');
          out.push('<rect class="soft" x="' + f(PX(x)) + '" y="' + f(PY(p)) + '" width="' + f(PX(x + h[k]) - PX(x)) +
            '" height="' + f(YB - PY(p)) + '"/>');
          var bw = PX(x + h[k]) - PX(x), bh = YB - PY(p), wl = names[k].length * 5.6, cx = PX(x + h[k] / 2);
          if (wl + 6 <= bw) {
            out.push(tx("num", cx, bh >= 13 ? YB - 3 : PY(p) - 3, names[k]));
          } else if (bw >= 9) {
            var ys = bh >= wl + 8 ? YB - 4 : PY(p) - 4;
            out.push('<text class="num" x="' + f(cx + 3.5) + '" y="' + f(ys) + '" transform="rotate(-90 ' + f(cx + 3.5) +
              " " + f(ys) + ')">' + names[k] + "</text>");
          }
        }
        x += h[k];
      }
      out.push(ln("ref", X0, PY(m.mean), X1, PY(m.mean)));
      out.push(tx("lab", PX(2.0), PY(m.mean) - 4, '<tspan class="it">P̄</tspan> = ' + t.num(m.mean, 0) + " W", "start"));
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 4));
      out.push(tx("lab", X0 + 4, YT - 2, '<tspan class="it">P</tspan><tspan class="sub" dy="3">m</tspan><tspan dy="-3"> (W)</tspan>', "start"));
      out.push(tx("lab", X1, H - 4, '<tspan class="it">t</tspan> (h)', "end"));
      return out.join("");
    },
  };
})());
