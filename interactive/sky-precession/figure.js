/* A1, chapter 1, fig:sky-pole-path. The path of the north celestial pole among the stars in the circle model of
   figs/A1/a1-01-pole-path.py. The pole turns about the pole of the ecliptic at the tilt 23.44 degrees, westward, one
   turn in 25 772 years. In the year t (astronomical count) its ecliptic longitude is 90 - 360 (t - 2000)/25772 degrees
   in the ecliptic frame of J2000. The map is the one of the still program: azimuthal equidistant about the pole of the
   ecliptic (cross), ecliptic longitude 90 degrees up, the longitude growing clockwise, 5.8 px for a degree. The stars
   are the 33 stars that the still program draws: magnitude 4.0 or brighter, inside its box. They sit at their J2000
   places with no proper motion, turned into the ecliptic frame with the tilt 23.4393 degrees of J2000. The model gives
   the angle from the pole of the year t to the nearest of these stars and the angle to Polaris. It also gives the
   declination of Vega, 90 degrees less its angle from the pole. The pole of the year is the large accent dot. When the
   nearest star is not Polaris, Thuban or Vega, its name is in the accent. At the start value 2000 the picture is the
   still picture. */
phbFigure("sky-precession", (function () {
  var W = 600, H = 350, CX = 293, CY = 172, S = 5.8;            // the centre of the map and px for a degree
  var EPS = 23.44, EPS0 = 23.4393, PERIOD = 25772, RAD = Math.PI / 180;
  // name, right ascension and declination of J2000 (degrees), V magnitude: the stars drawn by the still program
  var STARS = [
    ["Vega", 279.2346, 38.7836, 0.03], ["Deneb", 310.3579, 45.2803, 1.25], ["Alioth", 193.5071, 55.9597, 1.77],
    ["Dubhe", 165.9321, 61.7508, 1.79], ["Alkaid", 206.885, 49.3133, 1.86], ["Polaris", 37.9529, 89.2642, 2.02],
    ["Kochab", 222.6763, 74.1556, 2.08], ["Thuban", 211.097083, 64.375833, 3.65],
    ["Eltanin", 269.151667, 51.488889, 2.23], ["Rastaban", 262.608333, 52.301389, 2.79],
    ["δ Dra", 288.13875, 67.661667, 3.07], ["ζ Dra", 257.196667, 65.714722, 3.17],
    ["η Dra", 245.997917, 61.514167, 2.73], ["ι Dra", 231.2325, 58.966111, 3.29],
    ["χ Dra", 275.264167, 72.732778, 3.57], ["ξ Dra", 268.382083, 56.872778, 3.75],
    ["λ Dra", 172.850833, 69.331111, 3.84], ["κ Dra", 188.370833, 69.788333, 3.87],
    ["ε Dra", 297.043333, 70.267778, 3.83], ["Pherkad", 230.182083, 71.833889, 3.05],
    ["Alderamin", 319.645, 62.585556, 2.45], ["Alfirk", 322.165, 70.560833, 3.23],
    ["Errai", 354.836667, 77.6325, 3.21], ["ζ Cep", 332.71375, 58.201389, 3.35],
    ["ι Cep", 342.42, 66.200556, 3.52], ["δ Cyg", 296.24375, 45.130833, 2.87],
    ["Sadr", 305.557083, 40.256667, 2.2], ["Caph", 2.294542, 59.149778, 2.27],
    ["Schedar", 10.126833, 56.537333, 2.23], ["γ Cas", 14.177208, 60.71675, 2.47],
    ["Phecda", 178.457708, 53.69475, 2.44], ["Megrez", 183.8565, 57.032611, 3.31],
    ["Mizar", 200.98125, 54.925278, 2.27]];
  // the names that the still picture writes, and where the words sit (a direction on the page, y down)
  var D = 0.7071;
  var NAMES = {Polaris: [-D, -D], Kochab: [-1, 0], Thuban: [D, -D], Vega: [D, D], Deneb: [-1, 0], Eltanin: [0, 1],
               Alderamin: [1, 0], Dubhe: [-1, 0], Schedar: [0, 1]};
  // where the name of a star that the still does not name sits when it is the nearest star (clear of the path)
  var MORE = {Rastaban: [1, 0], "ι Dra": [-1, 0], "κ Dra": [1, 0], Errai: [-1, 0], Alfirk: [1, 0], "ι Cep": [-D, -D],
              "δ Cyg": [-D, -D]};
  var SAY = {Polaris: "polaris", Thuban: "thuban", Vega: "vega"};

  function ecl(ra, dec) {                                        // a J2000 place in the ecliptic frame of J2000
    var a = ra * RAD, d = dec * RAD, e = EPS0 * RAD;
    var x = Math.cos(d) * Math.cos(a), y = Math.cos(d) * Math.sin(a), z = Math.sin(d);
    return [x, y * Math.cos(e) + z * Math.sin(e), -y * Math.sin(e) + z * Math.cos(e)];
  }
  var V = STARS.map(function (s) { return ecl(s[1], s[2]); });
  function pole(t) {                                             // the north celestial pole in the year t
    var lam = (90 - 360 * (t - 2000) / PERIOD) * RAD, b = (90 - EPS) * RAD;
    return [Math.cos(b) * Math.cos(lam), Math.cos(b) * Math.sin(lam), Math.sin(b)];
  }
  function ang(a, b) {                                           // the angle between two unit vectors, in degrees
    var cx = a[1] * b[2] - a[2] * b[1], cy = a[2] * b[0] - a[0] * b[2], cz = a[0] * b[1] - a[1] * b[0];
    return Math.atan2(Math.sqrt(cx * cx + cy * cy + cz * cz), a[0] * b[0] + a[1] * b[1] + a[2] * b[2]) / RAD;
  }
  function where(v) {                                            // the place on the page
    var r = 90 - Math.asin(Math.max(-1, Math.min(1, v[2]))) / RAD, lam = Math.atan2(v[1], v[0]) - Math.PI / 2;
    return [CX + S * r * Math.sin(lam), CY - S * r * Math.cos(lam)];
  }
  function starR(mag) { return 1.35 * Math.max(0.7, Math.min(3.4, 0.7 + 0.53 * (4.5 - mag))); }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, st) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (st ? ' style="' + st + '"' : "") + "/>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  // a word beside the point (x, y), at the gap g in the direction (ux, uy)
  function word(c, x, y, ux, uy, g, s) {
    var a = ux > 0.38 ? "start" : ux < -0.38 ? "end" : "middle";
    return '<text class="' + c + '" x="' + f(x + ux * g) + '" y="' + f(y + uy * g + 3.8 + 4.5 * uy) +
      '" text-anchor="' + a + '">' + s + "</text>";
  }

  // the dates marked on the path: the years 10 000 BCE to 14 000 every 2000 years (no year 0)
  var MARKS = [];
  for (var y = 10000; y > 0; y -= 2000) MARKS.push([1 - y, y, true]);
  MARKS.push([1, 1, false]);
  for (y = 2000; y <= 14000; y += 2000) MARKS.push([y, y, false]);

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var P = pole(v.t), k = 0, d = 1e9;
      for (var i = 0; i < V.length; i++) {
        var a = ang(P, V[i]);
        if (a < d) { d = a; k = i; }
      }
      return { d: d, dpol: ang(P, V[5]), dvega: 90 - ang(P, V[0]), near: k, say: SAY[STARS[k][0]] || "other" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, p;
      var path = [];
      for (i = 0; i <= 720; i++) {
        p = where(pole(2000 + PERIOD * i / 720));
        path.push((i ? "L" : "M") + f(p[0]) + " " + f(p[1]));
      }
      out.push('<path class="path" style="stroke-width:1.3" d="' + path.join(" ") + '"/>');
      var pp = where(pole(v.t)), near = m.near;
      out.push(circ("dot-a", pp[0], pp[1], 4.5));               // under the stars, so that a star near it shows
      STARS.forEach(function (s, j) { p = where(V[j]); out.push(circ("dot", p[0], p[1], starR(s[3]))); });
      MARKS.forEach(function (mk) {
        var q = where(pole(mk[0])), ux, uy, s;
        out.push(circ("dot-a", q[0], q[1], 2.2));
        if (mk[0] === 2000) { ux = D; uy = -D; }                // as the still: clear of Polaris and of a star
        else if (mk[0] === 4000) { ux = D; uy = D; }
        else if (mk[0] === 6000) { ux = -1; uy = 0; }          // clear of the star iota Cephei above the mark
        else { ux = (q[0] - CX) / (S * EPS); uy = (q[1] - CY) / (S * EPS); }
        s = mk[1] >= 10000 ? t.num(mk[1] / 1000, 0) + " 000" : t.num(mk[1], 0);
        if (mk[2]) s += vi ? " TCN" : " BCE";
        else if (mk[1] === 1) s = vi ? "năm 1" : "1 CE";
        out.push(word("lab", q[0], q[1], ux, uy, 6, s));
      });
      // the names of the still, and the name of the nearest star in the accent when the sentence does not name it
      STARS.forEach(function (s, j) {
        var u = NAMES[s[0]], q = where(V[j]), c = "lab";
        if (j === near && !SAY[s[0]]) {
          c = "lab a";
          if (!u) u = MORE[s[0]];
          if (!u) {                                              // away from the cross
            var dx = q[0] - CX, dy = q[1] - CY, r = Math.sqrt(dx * dx + dy * dy);
            u = [dx / r, dy / r];
          }
        }
        if (u) out.push(word(c, q[0], q[1], u[0], u[1], starR(s[3]) + 2.4, s[0]));
      });
      out.push(ln("line", CX - 8.7, CY, CX + 8.7, CY, "stroke-width:1"), ln("line", CX, CY - 8.7, CX, CY + 8.7, "stroke-width:1"));
      return out.join("");
    },
  };
})());
