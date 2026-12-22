/* A1, chapter 2, fig:ems-phases-orbit. The Earth and the orbit of the Moon seen from above the north pole, with the
   light of the Sun from the right, as figs/A1/a1-02-phases-orbit.py: the eight places of the Moon of the still, each
   with its right half lit, and outside the orbit each Moon as it looks from the Earth, from Vietnam (the waxing Moon
   lit on the right). The reader sets the place of the Moon, the angle theta on the orbit anticlockwise from the
   direction of the Sun, and the accent ring marks that Moon. The elongation is E = theta up to 180 degrees and
   360 - theta past it; the Sun is far, so the phase angle is psi = 180 - E, and the lit fraction of the disc is
   k = (1 + cos psi)/2 (eq:ems-lit-fraction). The panel on the left draws the Moon at theta as it looks from the Earth,
   as moon_face of figs/A1/_a1_02.py: the terminator is half an ellipse with the half-width R cos psi. The age is the
   time since new Moon at the mean rate 360 degrees in the synodic month T_syn = 1/(1/T_sid - 1/T_yr)
   (eq:ems-synodic), 29.5306 d. The clock below is the Earth seen from the same place, its right half in daylight, with
   the local solar time of each point of its rim: 12:00 toward the Sun and 06:00 on the line between day and night,
   for an equinox day on the equator. The sky turns 15 degrees an hour, so the Moon rises, crosses the meridian and
   sets theta/15 hours after the Sun, the rough rule of exr:ems-quarter-lit: the rise is at 06:00 + theta/15. The
   accent dot is the place of the rim where the Moon at theta is on the eastern horizon, and the arrow along that
   horizon points to the Moon. The mean delay from one moonrise to the next is 1440 min (1/(1 - 1/T_syn) - 1),
   50.5 min (fig:ems-moonrise). The real times differ by up to hours, because the path of the Moon is tilted to the
   horizon and the Moon moves north and south of the equator. Not to scale, as the still. At the start values the
   accent ring is on the waxing crescent of the still, theta = 45 degrees, the Moon of ex:ems-crescent. */
phbFigure("ems-phases", (function () {
  var W = 600, H = 310, D = Math.PI / 180;
  var S = 69, OX = 364, OY = 155;                       // the scale (px per unit of the still) and the Earth
  var RO = 1.0, RF = 1.62, R_EARTH = 0.2, R_ORB = 0.085, R_FACE = 0.165;   // as the still program
  var PX = 75, FY = 80, FR = 34, KY = 208, KR = 40;      // the panel: the Moon seen from the Earth, and the clock
  var TSID = 27.321661, TYR = 365.256363;               // the sidereal month and the sidereal year (d)
  var TSYN = 1 / (1 / TSID - 1 / TYR);                   // eq:ems-synodic
  var DELAY = 1440 * (1 / (1 - 1 / TSYN) - 1);           // min, the mean delay of moonrise from one day to the next
  var PHASES = [[0, ["new Moon"], ["trăng non"]], [45, ["waxing crescent"], ["trăng lưỡi liềm", "đang tròn dần"]],
    [90, ["first quarter"], ["trăng thượng huyền"]], [135, ["waxing gibbous"], ["trăng khuyết", "đang tròn dần"]],
    [180, ["full Moon"], ["trăng tròn"]], [225, ["waning gibbous"], ["trăng khuyết", "đang khuyết dần"]],
    [270, ["last quarter"], ["trăng hạ huyền"]], [315, ["waning crescent"], ["trăng lưỡi liềm", "đang khuyết dần"]]];

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return OX + S * x; }
  function Y(y) { return OY - S * y; }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function mod(x, y) { return ((x % y) + y) % y; }
  // the clock time of h hours, to the nearest 5 minutes, from 00:00 to 23:55
  function hm(h) {
    var m = mod(Math.round(h * 12) * 5, 1440), hh = Math.floor(m / 60), mm = m % 60;
    return (hh < 10 ? "0" : "") + hh + ":" + (mm < 10 ? "0" : "") + mm;
  }
  // an arrow head with its tip at (x, y), pointing along the angle a (radians, counterclockwise from +x on the page)
  function head(c, x, y, a, len, half) {
    var ux = Math.cos(a), uy = -Math.sin(a);
    return '<polygon class="' + c + ' head" points="' + f(x) + "," + f(y) + " " + f(x - len * ux - half * uy) + "," +
      f(y - len * uy + half * ux) + " " + f(x - len * ux + half * uy) + "," + f(y - len * uy - half * ux) + '"/>';
  }
  // the Moon (or the Earth) at (x, y) of radius r as it looks at the phase angle psi, as moon_face of _a1_02.py: the
  // dark disc, the lit part between the limb on the lit side and the half ellipse of the terminator, and the edge
  function face(x, y, r, psi, waxing, sw) {
    var s = waxing ? 1 : -1, c = Math.cos(psi * D), p = [], n = 36, j, t;
    for (j = 0; j <= n; j++) { t = (-90 + 180 * j / n) * D; p.push(f(x + s * r * Math.cos(t)) + "," + f(y - r * Math.sin(t))); }
    for (j = n; j >= 0; j--) { t = (-90 + 180 * j / n) * D; p.push(f(x - s * r * c * Math.cos(t)) + "," + f(y - r * Math.sin(t))); }
    return circ("fill-grid", x, y, r) + '<polygon class="bg" points="' + p.join(" ") + '"/>' +
      circ("line", x, y, r, ' style="stroke-width:' + sw + '"');
  }
  // a label of one or two lines beside the point (px, py) in the direction a (degrees), a gap g away: the box meets
  // the point by its side or, on a diagonal, by its corner, as the pos= of a label of the still
  function label(c, px, py, a, g, lines) {
    var w = 0, h = 12 * lines.length, ux = Math.cos(a * D), uy = -Math.sin(a * D), i, out = "";
    lines.forEach(function (s) { w = Math.max(w, 6 * s.length + 2); });
    var kx = Math.max(-1, Math.min(1, Math.SQRT2 * ux)), ky = Math.max(-1, Math.min(1, Math.SQRT2 * uy));
    var cx = px + g * ux + kx * w / 2, cy = py + g * uy + ky * h / 2;
    for (i = 0; i < lines.length; i++) out += tx(c, cx, cy - h / 2 + 12 * i + 9.5, lines[i]);
    return out;
  }
  // the phase angle and the waxing flag of the Moon at theta, as phase_angle of the still program
  function phase(th) { var e = th <= 180 ? th : 360 - th; return [180 - e, th < 180]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th = v.th, E = th <= 180 ? th : 360 - th, psi = 180 - E, lag = th / 15, say;
      if (th === 0 || th === 360) say = "new";
      else if (th < 90) say = "waxcres";
      else if (th === 90) say = "firstq";
      else if (th < 180) say = "waxgib";
      else if (th === 180) say = "full";
      else if (th < 270) say = "wangib";
      else if (th === 270) say = "lastq";
      else say = "wancres";
      return { th: th, E: E, psi: psi, k: (1 + Math.cos(psi * D)) / 2, age: th / 360 * TSYN, lag: lag,
        rise: hm(6 + lag), transit: hm(12 + lag), set: hm(18 + lag), Tsyn: TSYN, rate: 360 / TSYN, delay: DELAY,
        say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", th = v.th, a = th * D, j, u;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the orbit, and the four arrows of the motion, anticlockwise
      out.push(circ("muted", OX, OY, S * RO));
      [20, 110, 200, 290].forEach(function (a0) {
        var p = [];
        for (j = 0; j <= 10; j++) { u = (a0 + 14 * j / 10) * D; p.push(f(X(RO * Math.cos(u))) + "," + f(Y(RO * Math.sin(u)))); }
        out.push('<polyline class="line" points="' + p.join(" ") + '" style="stroke-width:1.2"/>');
        u = (a0 + 14) * D;
        out.push(head("vel", X(RO * Math.cos(u)), Y(RO * Math.sin(u)), u + Math.PI / 2, 7, 2.8));
      });
      // the eight places of the still: the Moon on the orbit, right half lit, and outside it the Moon seen from the Earth
      PHASES.forEach(function (ph) {
        var c = Math.cos(ph[0] * D), s = Math.sin(ph[0] * D), q = phase(ph[0]);
        out.push(ln("muted", X((RO + R_ORB + 0.05) * c), Y((RO + R_ORB + 0.05) * s), X((RF - R_FACE - 0.05) * c),
          Y((RF - R_FACE - 0.05) * s), ' style="stroke-dasharray:1 2"'));
        out.push(face(X(RO * c), Y(RO * s), S * R_ORB, 90, true, 1));
        out.push(face(X(RF * c), Y(RF * s), S * R_FACE, q[0], q[1], 1.2));
        out.push(label("lab", X((RF + R_FACE + 0.02) * c), Y((RF + R_FACE + 0.02) * s), ph[0], 3, vi ? ph[2] : ph[1]));
      });
      // the Earth, its right half lit
      out.push(face(OX, OY, S * R_EARTH, 90, true, 1.2));
      // its name below it, as the still, or above it when the arc of E runs below
      out.push(tx("lab", OX, th <= 180 ? OY + S * R_EARTH + 14 : OY - S * R_EARTH - 6, vi ? "Trái Đất" : "Earth"));
      // the direction of the Sun, the line of sight to the Moon at theta and the elongation E between them
      var ca = Math.cos(a), sa = Math.sin(a), r0 = S * R_EARTH + 2, r1 = S * (RO - R_ORB) - 4, re = 0.5 * S;
      out.push(ln("ref", OX + r0, OY, OX + S * 0.62, OY));
      out.push(ln("ref", OX + r0 * ca, OY - r0 * sa, OX + r1 * ca, OY - r1 * sa));
      if (m.E >= 1) {
        var sgn = th <= 180 ? 1 : -1, p = [];
        for (j = 0; j <= 40; j++) { u = sgn * m.E * j / 40 * D; p.push(f(OX + re * Math.cos(u)) + "," + f(OY - re * Math.sin(u))); }
        out.push('<polyline class="path" points="' + p.join(" ") + '" style="stroke-width:1.3"/>');
        if (m.E >= 14) {
          u = sgn * m.E / 2 * D;
          out.push(tx("lab it a", OX + (re + 9) * Math.cos(u), OY - (re + 9) * Math.sin(u) + 3.8, "E"));
        }
      }
      // the Moon at theta, on the orbit, in the accent ring
      out.push(face(X(RO * ca), Y(RO * sa), S * R_ORB, 90, true, 1));
      out.push(circ("path", X(RO * ca), Y(RO * sa), S * R_ORB + 3.5));
      // the light of the Sun from the right
      [1.5, 0.9, 0.3, -0.3, -0.9, -1.5].forEach(function (y) {
        out.push(ln("force", X(3.35), Y(y), X(2.75) + 6, Y(y), ' style="stroke-width:1"'));
        out.push(head("force", X(2.75), Y(y), Math.PI, 7, 2.8));
      });
      (vi ? ["ánh sáng", "Mặt Trời"] : ["sunlight"]).forEach(function (w, i, all) {
        out.push(tx("lab a", X(3.35), Y(1.5) - 6 - 12 * (all.length - 1 - i), w, "end"));
      });
      out.push(tx("num", X(-3.1), Y(1.95) + 3.5, vi ? "nhìn từ phía trên cực bắc" : "seen from above the north pole", "start"));
      out.push(tx("num", X(-3.1), Y(-1.95) + 3.5, vi ? "không theo tỉ lệ" : "not to scale", "start"));

      // the panel: the Moon at theta seen from the Earth, and its lit fraction
      var q = phase(th);
      out.push(tx("num", PX, FY - FR - 12, vi ? "nhìn từ Trái Đất" : "seen from the Earth"));
      out.push(face(PX, FY, FR, q[0], q[1], 1.5));
      out.push(tx("lab", PX, FY + FR + 16, it("k") + " = " + t.num(m.k, 3)));
      // the clock: the Earth from above the north pole, with the local solar time of each point of its rim
      out.push(face(PX, KY, KR, 90, true, 1.5));
      for (j = 0; j < 24; j++) {
        u = (j - 12) * 15 * D;
        var l = j % 6 === 0 ? 6 : 3;
        out.push(ln("tick", PX + (KR + 1) * Math.cos(u), KY - (KR + 1) * Math.sin(u), PX + (KR + 1 + l) * Math.cos(u),
          KY - (KR + 1 + l) * Math.sin(u)));
      }
      // the hours inside the rim, clear of the arrow outside it
      out.push(tx("num", PX + KR - 4, KY + 3.5, "12:00", "end"), tx("num", PX - KR + 4, KY + 3.5, "00:00", "start"),
        tx("num", PX, KY - KR + 13, "18:00"), tx("num", PX, KY + KR - 6, "06:00"));
      // the place of the rim where the Moon at theta rises: its horizon, the arrow to the Moon along it, and the place
      var al = (th - 90) * D, ox = PX + KR * Math.cos(al), oy = KY - KR * Math.sin(al), hx = Math.cos(a), hy = -Math.sin(a);
      out.push(ln("muted", ox - 14 * hx, oy - 14 * hy, ox + 24 * hx, oy + 24 * hy));
      out.push(ln("force", ox, oy, ox + 18 * hx, oy + 18 * hy, ' style="stroke-width:1.3"'));
      out.push(head("force", ox + 24 * hx, oy + 24 * hy, a, 7, 2.8));
      out.push(circ("dot-a", ox, oy, 3.2));
      out.push(tx("lab a", PX, H - 22, (vi ? "trăng mọc " : "moonrise ") + m.rise));
      out.push(tx("num", PX, H - 8, (vi ? "ngày sau: +" : "next day: +") + t.num(m.delay, 1) + (vi ? " phút" : " min")));
      return out.join("");
    },
  };
})());
