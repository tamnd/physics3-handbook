/* A1, chapter 11, fig:hub-raisin. Raisin bread as a model of the Hubble law, as the still program
   figs/A1/a1-11-raisin.py: five raisins A to E in a line, 1 cm apart at the start, in a loaf in which every length
   grows by half in one hour. The loaf grows at a steady rate: a length L0 at the start is L0 (1 + 0.5 t) after t
   hours, so each raisin moves away from any other at a steady speed of 0.5 cm/h for each centimetre between them at
   the start. These are the speeds of the still and of sec:hub-hubble-law: seen from A, 0.5, 1, 1.5 and 2 cm/h for
   the raisins 1 to 4 cm away; seen from C, 0.5 cm/h for B and D and 1 cm/h for A and E.

   The reader sets the time t from 0 to 2 h and the raisin that looks. The top row is the loaf at the start, the
   bottom row the loaf at t, with an arrow from each raisin, its length in step with its speed away from the chosen
   one. At any t the speed is the distance now times the same number, v = H d, with H = 0.5/(1 + 0.5 t) per hour for
   every raisin and every observer: 0.5 per hour at the start, 1/3 per hour after one hour, when the raisins are
   1.5 cm apart as in the still. The speeds do not change, the distances grow, so H falls with time. At the start,
   t = 0 seen from A, the speeds are those of the text. */
phbFigure("hub-raisin", (function () {
  var W = 640, H = 290;
  var NAMES = ["A", "B", "C", "D", "E"], X0 = [0, 1, 2, 3, 4], RATE = 0.5;   // cm, and the growth per hour
  var CM = 60, XA = 80, ARROW = 28;          // px per cm, the place of A, px per cm/h
  var TOP = 70, LOW = 200;                   // the middle of the two loaves
  var BLUE = "#2850c8", DOUGH = "#f0dcb4", CRUST = "#b07a3c", RAISIN = "#4a2a3a";

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function num(x, vi) { var s = String(Math.round(x * 100) / 100); return vi ? s.replace(".", ",") : s; }
  function fix(x, k, vi) { var s = x.toFixed(k); return vi ? s.replace(".", ",") : s; }

  // a loaf from -0.6 to 4.6 cm at the start, grown by the factor s, with its raisins
  function loaf(y, s) {
    var a = XA - 0.6 * s * CM, b = XA + 4.6 * s * CM, out = [];
    out.push('<rect x="' + f(a) + '" y="' + f(y - 22) + '" width="' + f(b - a) + '" height="44" rx="20" style="fill:' +
      DOUGH + ";stroke:" + CRUST + ';stroke-width:1.5"/>');
    X0.forEach(function (x, i) {
      var px = XA + x * s * CM;
      out.push('<ellipse cx="' + f(px) + '" cy="' + f(y) + '" rx="5" ry="3.8" style="fill:' + RAISIN + '"/>',
        tx("lab", px, y + 20, NAMES[i]));
    });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(v.home) - 1, s = 1 + RATE * v.t, m = {}, far = 0;
      X0.forEach(function (x, i) {
        var d0 = x - X0[k];
        m["d" + NAMES[i]] = d0 * s;              // cm, + to the right
        m["v" + NAMES[i]] = RATE * d0;           // cm/h
        far = Math.max(far, Math.abs(d0));
      });
      m.s = s; m.gap = s; m.H = RATE / s; m.dfar = far * s; m.vfar = RATE * far;
      m.home = NAMES[k]; m.t_en = num(v.t, false); m.t_vi = num(v.t, true);
      m.gap_en = fix(s, 2, false); m.gap_vi = fix(s, 2, true);
      m.say = v.t === 0 ? "start" : "later";
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k = Math.round(v.home) - 1, s = m.s;
      out.push(tx("lab", 12, TOP - 34, vi ? "lúc đầu, các hạt nho khô cách nhau 1 cm" : "at the start, the raisins 1 cm apart", "start"));
      out = out.concat(loaf(TOP, 1));
      out.push(tx("lab", 12, LOW - 50, (vi ? "sau " : "after ") + it("t") + " = " + (vi ? m.t_vi : m.t_en) + " h, " +
        (vi ? "nhìn từ " : "seen from ") + m.home, "start"));
      out = out.concat(loaf(LOW, s));
      // the chosen raisin, ringed
      var hx = XA + X0[k] * s * CM;
      out.push('<circle cx="' + f(hx) + '" cy="' + f(LOW) + '" r="8" style="fill:none;stroke:' + BLUE + ';stroke-width:1.6"/>');
      // the arrows of the speeds away from the chosen raisin, above the loaf, and the speeds in cm/h
      X0.forEach(function (x, i) {
        var vv = m["v" + NAMES[i]];
        if (vv === 0) return;
        var px = XA + x * s * CM, y = LOW - 30, e = px + vv * ARROW, dir = vv > 0 ? 1 : -1;
        out.push('<line x1="' + f(px) + '" y1="' + f(y) + '" x2="' + f(e - 6 * dir) + '" y2="' + f(y) +
          '" style="stroke:' + BLUE + ';stroke-width:1.8"/>');
        out.push('<path style="fill:' + BLUE + '" d="M' + f(e) + " " + f(y) + "L" + f(e - 8 * dir) + " " + f(y - 3.5) +
          "L" + f(e - 8 * dir) + " " + f(y + 3.5) + 'Z"/>');
        out.push('<line x1="' + f(px) + '" y1="' + f(y + 4) + '" x2="' + f(px) + '" y2="' + f(LOW - 6) +
          '" style="stroke:' + BLUE + ';stroke-width:0.6;stroke-dasharray:2 2"/>');
        out.push(tx("num", (px + e) / 2, y - 6, fix(Math.abs(vv), 1, vi), "middle", ' style="fill:' + BLUE + '"'));
      });
      // a bar of 1 cm, and the unit of the speeds
      out.push('<line class="axis" x1="' + f(XA) + '" y1="' + f(H - 22) + '" x2="' + f(XA + CM) + '" y2="' + f(H - 22) + '"/>',
        tx("num", XA + CM + 6, H - 18, "1 cm", "start"),
        tx("num", W - 12, H - 18, (vi ? "tốc độ ra xa " : "speeds away from ") + m.home + " (cm/h)", "end",
          ' style="fill:' + BLUE + '"'));
      return out.join("");
    },
  };
})());
