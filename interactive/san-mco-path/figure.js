/* F1, chapter 12, fig:san-opening (sec:san-units). The lowest point of the path of the Mars Climate Orbiter in a
   simple model. The impulses of the small thruster firings were in pound-force seconds and were read as newton
   seconds. The reader sets the factor f by which the numbers of the file are multiplied to give newton seconds: 1 as
   the program did, 4.448 (LBF) as it should have done. The part 1 - f/LBF of each push is lost, and the model makes
   the miss of the lowest point grow in proportion to that part, from the planned 226 km at f = LBF to the 57 km found
   by the board at f = 1 (mcomib1999, as figs/F1/f1-12-opening.py through _f1_12). Side view, with the heights to
   scale and the distance along the path not to scale: the surface of Mars, the band under 80 km that the orbiter
   could not survive, the planned path dashed and the path of the model in the accent. */
phbFigure("san-mco-path", (function () {
  var W = 400, H = 250, LBF = 0.45359237 * 9.80665, PLANNED = 226, FOUND = 57, SURVIVE = 80;
  var XC = 215, Y0 = 214, YK = 0.66, BEND = 36;
  function f(x) { return Number(x).toFixed(2); }
  function Y(h) { return Y0 - YK * h; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + s +
      "</text>";
  }
  function height(fac) {                        // the lowest point of the model, km
    return PLANNED - (PLANNED - FOUND) * (1 - fac / LBF) / (1 - 1 / LBF);
  }
  function path(c, h) {                         // a path with its lowest point h km up, bending away on both sides
    var pts = [];
    for (var x = 40; x <= 392; x += 4) {
      var s = (x - XC) / (392 - XC);
      pts.push(f(x) + "," + f(Y(h) - BEND * s * s));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = height(v.f);
      return { h: h, lost: 100 * (1 - v.f / LBF),
        say: Math.abs(v.f - LBF) < 0.005 ? "right" : h < SURVIVE ? "low" : "safe" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var hk;
      out.push('<rect class="fill-soft" x="40" y="' + f(Y(SURVIVE)) + '" width="352" height="' + f(Y0 - Y(SURVIVE)) + '"/>');
      for (hk = 50; hk <= 250; hk += 50) {
        out.push(ln("grid", 40, Y(hk), 392, Y(hk)));
        out.push(tx("num", 34, Y(hk) + 4, String(hk), "end"));
      }
      out.push(ln("ref", 40, Y(SURVIVE), 392, Y(SURVIVE)));
      out.push(tx("lab", 44, Y0 - 6, en ? "under 80 km the orbiter does not survive" :
        "d\u01b0\u1edbi 80 km t\u00e0u kh\u00f4ng s\u1ed1ng s\u00f3t", "start"));
      out.push('<rect class="ground" x="40" y="' + f(Y0) + '" width="352" height="' + f(H - Y0) + '"/>');
      out.push(tx("lab", XC, Y0 + 22, en ? "Mars" : "Sao H\u1ecfa"));
      out.push(tx("num", 34, Y0 + 4, "0", "end"));
      out.push(tx("lab", 4, 14, en ? "height (km)" : "\u0111\u1ed9 cao (km)", "start"));
      out.push(path("alt", PLANNED));
      out.push(tx("lab", XC, Y(PLANNED) - 8, en ? "planned" : "d\u1ef1 ki\u1ebfn"));
      out.push(path("path", m.h));
      out.push('<circle class="dot-a" cx="' + XC + '" cy="' + f(Y(m.h)) + '" r="4"/>');
      var num = Math.round(m.h) + " km";
      out.push(tx("lab a", XC + 8, Y(m.h) + 17, num, "start"));
      return out.join("");
    },
  };
})());
