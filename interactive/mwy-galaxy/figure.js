/* A1, chapter 10, fig:mwy-orbit. The galaxy seen from the north galactic pole, with the orbit of the Sun, as the still
   program figs/A1/a1-10-orbit.py. The disk turns clockwise in this view. Every star goes around on a circle at the
   same speed v0 = 230 km/s (a flat rotation curve, eilers2019), so a star at the radius R takes 2 pi R / v0: the Sun,
   at R0 = 8.2 kpc, takes 219 million years (ex:mwy-sun-orbit). 230 km/s is 0.2352 kpc per million years, from
   1 kpc = 3.0857e19 m and 1 Myr = 3.15576e13 s. The reader sets the time t in millions of years and the radius R of a
   second star. The model gives the periods and the turns of the Sun and the star, and how many turns the stars at
   4.6 kpc have gained on the stars at 15 kpc. The grey line is the arm of the sketch of fig:mwy-orbit at t = 0 (a
   logarithmic spiral of pitch 12 degrees from 4.6 to 15 kpc). The dots of accent colour are the stars that lay on it
   at t = 0, each carried along its own circle: if an arm were always made of the same stars, the flat curve would
   wind it up: the 4.6 kpc end gains a turn on the 15 kpc end every 2 pi / (v0 (1/4.6 - 1/15)) = 177 million years. The
   arms of real galaxies do not wind up like that, so they cannot be made of the same stars for ever. */
phbFigure("mwy-galaxy", (function () {
  var W = 640, H = 330;
  var CX = 170, CY = 165, K = 9.2;                      // the centre (px) and px per kpc
  var R0 = 8.2, V0 = 230.0, RE = 15.0, HD = 2.6;
  var KPC = 3.0857e19, MYR = 3.15576e13;
  var VK = V0 * 1e3 * MYR / KPC;                        // kpc per Myr
  var PITCH = 12 * Math.PI / 180, A0 = 60 * Math.PI / 180 + 0.39, RA = 4.6, NA = 60;
  var TWO = 2 * Math.PI;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r, style) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function pathd(c, pts) {
    var d = pts.map(function (p, i) { return (i ? "L" : "M") + f(p[0]) + " " + f(p[1]); }).join("");
    return '<path class="' + c + '" d="' + d + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function mark(s, vi) { return vi ? s.replace(".", ",") : s; }
  // the screen point of the angle phi (radians, counterclockwise from +x) at the radius r (kpc)
  function P(r, phi) { return [CX + K * r * Math.cos(phi), CY - K * r * Math.sin(phi)]; }
  function period(r) { return TWO * r / VK; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ts = period(R0), tr = period(v.R);
      var wind = v.t * VK * (1 / RA - 1 / RE) / TWO;
      return {
        T_sun: ts, T_star: tr, n_sun: v.t / ts, n_star: v.t / tr, wind: wind,
        Ts_en: mark(ts.toFixed(0), false), Ts_vi: mark(ts.toFixed(0), true),
        Tr_en: mark(tr.toFixed(0), false), Tr_vi: mark(tr.toFixed(0), true),
        R_en: mark(v.R.toFixed(1), false), R_vi: mark(v.R.toFixed(1), true),
        ratio_en: mark((v.R / R0).toFixed(2), false), ratio_vi: mark((v.R / R0).toFixed(2), true),
        say: v.R < R0 - 0.05 ? "inner" : v.R > R0 + 0.05 ? "outer" : "same",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = 30; k >= 1; k--) {
        var rr = k * 0.5;
        out.push(circ("fill-ink", CX, CY, rr * K, "fill-opacity:" + f(0.04 + 0.4 * Math.exp(-rr / HD))));
      }
      out.push(circ("dot", CX, CY, 2.5));
      // the arm at t = 0 and the stars that lay on it, each moved clockwise by v0 t / r
      var arm0 = [], arm = [];
      for (k = 0; k <= NA; k++) {
        var r = RA * Math.pow(RE / RA, k / NA), phi = A0 + Math.log(r / RA) / Math.tan(PITCH);
        arm0.push(P(r, phi));
        arm.push(P(r, phi - v.t * VK / r));
      }
      out.push(pathd("muted", arm0));
      arm.forEach(function (p) { out.push(circ("dot-a", p[0], p[1], 1.6)); });
      // the orbit of the Sun and the circle of the second star
      out.push('<circle class="alt" cx="' + f(CX) + '" cy="' + f(CY) + '" r="' + f(R0 * K) + '"/>');
      out.push('<circle class="ref" cx="' + f(CX) + '" cy="' + f(CY) + '" r="' + f(v.R * K) + '"/>');
      var ps = P(R0, -Math.PI / 2 - v.t * VK / R0), pr = P(v.R, -Math.PI / 2 - v.t * VK / v.R);
      out.push(circ("sun", ps[0], ps[1], 5), circ("dot", pr[0], pr[1], 3.5));
      out.push(tx("lab", ps[0], ps[1] - 9, vi ? "Mặt Trời" : "Sun"));
      out.push(tx("lab", pr[0], pr[1] + (pr[1] > H - 22 ? -9 : 15), vi ? "sao" : "star"));
      out.push(tx("num", 14, H - 12, it("t") + " = " + mark(String(v.t), vi) + (vi ? " triệu năm" : " million years"),
        "start"));

      // the numbers on the right
      var x = 360, y = 60, dy = 22;
      out.push(tx("lab", x, y, vi ? "Một vòng quanh tâm, với 230 km/s:" : "One turn around the centre, at 230 km/s:",
        "start"));
      out.push(tx("num", x, y + dy, (vi ? "Mặt Trời, 8,2 kpc: " : "Sun, 8.2 kpc: ") + (vi ? m.Ts_vi : m.Ts_en) +
        (vi ? " triệu năm" : " million years"), "start"));
      out.push(tx("num", x, y + 2 * dy, (vi ? "sao, " : "star, ") + (vi ? m.R_vi : m.R_en) + " kpc: " +
        (vi ? m.Tr_vi : m.Tr_en) + (vi ? " triệu năm" : " million years"), "start"));
      out.push(tx("lab", x, y + 4 * dy, vi ? "Số vòng đã đi:" : "Turns so far:", "start"));
      out.push(tx("num", x, y + 5 * dy, (vi ? "Mặt Trời: " : "Sun: ") + mark(m.n_sun.toFixed(2), vi), "start"));
      out.push(tx("num", x, y + 6 * dy, (vi ? "sao: " : "star: ") + mark(m.n_star.toFixed(2), vi), "start"));
      out.push(tx("num", x, y + 7 * dy, (vi ? "đầu trong của nhánh hơn đầu ngoài: " :
        "inner end of the arm ahead of the outer end: ") + mark(m.wind.toFixed(1), vi), "start"));
      return out.join("");
    },
  };
})());
