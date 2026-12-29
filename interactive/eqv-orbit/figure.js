/* R1, chapter 12, fig:eqv-orbit. A clock on a circular orbit of radius r about an Earth of radius R = 6371 km
   that does not turn, against a clock on the ground, as figs/R1/r1-12-orbit.py. Left, the Earth and the orbit to
   scale, with the satellite on it. Right, the daily gains in us against r from R to 50 thousand km: from the
   height, GM_E/c^2 (1/R - 1/r) (eq:eqv-potential, muted); from the speed, -GM_E/(2rc^2) (muted, dashed); and
   their sum, eq:eqv-orbit (accent), with a dot on each at the slider. The start is the orbit of GPS. */
phbFigure("eqv-orbit", (function () {
  var W = 460, H = 300;
  var C = 299792458, GM = 3.986004418e14, R = 6.371, DAY = 86400;
  var EX = 82, EY = 140, ES = 1.45;                     // the centre of the Earth and pixels per 1000 km
  var PX0 = 210, PX1 = 420, PY0 = 262, PY1 = 40;        // the plot: r 0..50 across, gain -40..60 up
  var RM = 50, YL = -40, YM = 60;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '" fill="none" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); })
      .join(" ") + '"' + (extra || "") + "/>";
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" fill="none" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function px(r) { return PX0 + (PX1 - PX0) * r / RM; }
  function py(g) { return PY0 - (PY0 - PY1) * (g - YL) / (YM - YL); }
  function minus(k) { return k < 0 ? "−" + String(-k) : String(k); }
  function model(r) {
    var rr = r * 1e6, k = GM / (C * C);
    var hg = k * (1 / (R * 1e6) - 1 / rr) * DAY * 1e6, sl = -k / (2 * rr) * DAY * 1e6;
    return { height: hg, speed: sl, sum: hg + sl, v: Math.sqrt(GM / rr) / 1e3,
      period: 2 * Math.PI * Math.sqrt(rr * rr * rr / GM) / 3600 };
  }
  var DASHED = ' stroke-dasharray="5 3"', DOTTED = ' stroke-dasharray="1.5 3"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = model(v.r);
      m.say = Math.abs(m.sum) < 0.05 ? "zero" : (m.sum > 0 ? "gain" : "lose");
      return m;
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, q, r;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the Earth and the orbit, to scale
      out.push('<circle class="fill" cx="' + f(EX) + '" cy="' + f(EY) + '" r="' + f(ES * R) + '"/>');
      out.push(circ("path a", EX, EY, ES * v.r));
      out.push(dot("dot-a", EX + ES * v.r * Math.cos(-0.6), EY + ES * v.r * Math.sin(-0.6), 4));
      out.push(ln("muted", EX, EY + ES * R, EX, 228));
      out.push(tx("lab", EX, 242, vi ? "Trái Đất" : "Earth"));
      out.push(tx("lab", EX, H - 14, it("r") + " = " + t.num(v.r, 2) + (vi ? " nghìn km" : " thousand km")));
      // the plot of the gains against r
      out.push(ln("axis", px(0), py(YL), px(RM) + 10, py(YL)), ln("axis", px(0), py(YL), px(0), py(YM) - 10));
      for (k = 0; k <= RM; k += 10) {
        out.push(ln("tick", px(k), py(YL), px(k), py(YL) + 4), tx("num", px(k), py(YL) + 15, String(k)));
      }
      for (k = YL; k <= YM; k += 20) {
        out.push(ln("tick", px(0) - 4, py(k), px(0), py(k)), tx("num", px(0) - 7, py(k) + 3.5, minus(k), "end"));
      }
      out.push(ln("muted", px(0), py(0), px(RM), py(0), DOTTED));
      out.push(tx("lab", px(RM), py(YL) + 32, it("r") + " (10<tspan dy=\"-4\" font-size=\"75%\">3</tspan>" +
        "<tspan dy=\"4\"> km)</tspan>", "end"));
      out.push(tx("lab", px(0) + 6, py(YM) - 12, (vi ? "nhanh hơn (µs/ngày)" : "gain (µs/day)"), "start"));
      var ph = [], ps = [], pm = [];
      for (k = 0; k <= 300; k++) {
        r = R + (RM - R) * k / 300;
        q = model(r);
        ph.push([px(r), py(q.height)]); ps.push([px(r), py(q.speed)]); pm.push([px(r), py(q.sum)]);
      }
      out.push(poly("muted", ph), poly("muted", ps, DASHED), poly("path a", pm));
      out.push(tx("lab", px(RM) - 2, py(model(RM).height) - 7, vi ? "độ cao" : "height", "end"));
      out.push(tx("lab", px(RM) - 2, py(model(RM).speed) + 15, vi ? "tốc độ" : "speed", "end"));
      out.push(tx("lab a", px(RM) - 2, py(model(RM).sum) + 15, vi ? "tổng" : "sum", "end"));
      out.push(ln("muted", px(v.r), py(YL), px(v.r), py(m.height), DOTTED));
      out.push(dot("dot", px(v.r), py(m.height), 3), dot("dot", px(v.r), py(m.speed), 3), dot("dot-a", px(v.r), py(m.sum), 4));
      return out.join("");
    },
  };
})());
