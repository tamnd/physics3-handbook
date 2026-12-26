/* A1, chapter 13, fig:exo-transit, moving: a planet crosses the disk of its star, and the light curve below. The
   reader sets the ratio of the radii k = R_p / R_star (0.02 to 0.25), the impact parameter b (0 to 0.95, in units of
   R_star) and the limb darkening u of eq:str-limb in the linear law I = 1 - u (1 - cos theta) (0 to 1).
   The covered share of the disk is the area of overlap of two circles of radii 1 and k at the distance z of their
   centres, over pi. With limb darkening the share is weighted by the brightness behind the planet, taken at the
   middle of the covered part, over the mean brightness 1 - u/3 of the disk: the small-planet approximation, good to
   about 1 percent of the depth for k = 0.1 (the program of exr:exo-program gives 0.01248 for k = 0.1, b = 0,
   u = 0.6, and this model 0.0125). The duration is eq:exo-duration, T14 = (P / pi) (R_star / a)
   sqrt((1 + k)^2 - b^2), for P = 3 d and a / R_star = 10, as in exr:exo-program: 2.246 h for k = 0.1, b = 0.5.
   The picture: the star shaded by its limb darkening, the path of the planet at the height b with the planet at
   mid-transit and at the four contacts, and the light curve against the position along the path. */
phbFigure("exo-transit", (function () {
  var W = 640, H = 360;
  var P_H = 72, AR = 10;                                  // the period (h) and a / R_star
  var CX = 320, CY = 105, R = 75;                          // the star (px)
  var LX0 = 80, LX1 = 560, LY0 = 220, LY1 = 320, XS = 1.6; // the light curve: positions -XS..XS

  function f2(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f2(x1) + '" y1="' + f2(y1) + '" x2="' + f2(x2) + '" y2="' + f2(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r, style) {
    return '<circle class="' + c + '" cx="' + f2(x) + '" cy="' + f2(y) + '" r="' + f2(r) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" width="' + f2(w) + '" height="' + f2(h) + '"/>';
  }
  function overlap(z, k) {                                // the covered share of a disk of radius 1
    if (z >= 1 + k) return 0;
    if (z <= 1 - k) return k * k;
    var k0 = Math.acos((k * k + z * z - 1) / (2 * k * z)), k1 = Math.acos((1 - k * k + z * z) / (2 * z));
    return (k * k * k0 + k1 - 0.5 * Math.sqrt(Math.max(0, 4 * z * z - Math.pow(1 + z * z - k * k, 2)))) / Math.PI;
  }
  function bright(r, u) { return 1 - u * (1 - Math.sqrt(Math.max(0, 1 - r * r))); }
  function flux(z, k, u) {
    var lam = overlap(z, k);
    if (lam === 0) return 1;
    var r = z <= 1 - k ? z : Math.min(1, (z - k + 1) / 2);
    return 1 - lam * bright(r, u) / (1 - u / 3);
  }
  function pct(x, vi) { var s = (100 * x).toFixed(x < 0.01 ? 3 : 2); return (vi ? s.replace(".", ",") : s) + " %"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.k, b = v.b, u = v.u;
      var depth = 1 - flux(b, k, u), k2 = k * k;
      var T14 = P_H / Math.PI / AR * Math.sqrt(Math.pow(1 + k, 2) - b * b);
      var graze = b > 1 - k;
      return {
        depth: depth, k2: k2, ratio: depth / k2, T14: T14,
        depth_en: pct(depth, false), depth_vi: pct(depth, true),
        ratio_en: (depth / k2).toFixed(2),
        ratio_vi: (depth / k2).toFixed(2).replace(".", ","),
        say: graze ? "graze" : u === 0 ? "flat" : "round",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rect("bg", 0, 0, W, H)], j;
      // the star in rings of its brightness
      for (j = 10; j >= 1; j--) {
        var r = j / 10, op = 0.15 + 0.55 * bright(r - 0.05, v.u);
        out.push(circ("fill-soft", CX, CY, R * r, "fill-opacity:" + op.toFixed(3) + ";stroke:none"));
      }
      out.push(circ("line", CX, CY, R, "fill:none"));
      // the path, the contacts and the planet at mid-transit
      var py = CY + R * v.b;
      out.push(ln("ref", CX - 1.6 * R, py, CX + 1.6 * R, py, "stroke-dasharray:4 3"));
      var c1 = Math.sqrt(Math.max(0, Math.pow(1 + v.k, 2) - v.b * v.b));
      var c2 = v.b < 1 - v.k ? Math.sqrt(Math.pow(1 - v.k, 2) - v.b * v.b) : null;
      [-c1, c1].concat(c2 === null ? [] : [-c2, c2]).forEach(function (x) {
        out.push(circ("line", CX + R * x, py, R * v.k, "fill:none;stroke-dasharray:2 2"));
      });
      out.push(circ("fill-ink", CX, py, R * v.k));
      out.push(ln("tick", CX + 1.7 * R, CY, CX + 1.7 * R, py), tx("lab", CX + 1.7 * R + 6, (CY + py) / 2 + 4,
        '<tspan class="it">b</tspan>', "start"));
      // the light curve
      var lo = 1 - Math.max(0.005, 1.25 * (1 - flux(0, v.k, v.u)), 1.25 * m.depth);
      var X = function (x) { return LX0 + (x + XS) / (2 * XS) * (LX1 - LX0); };
      var Y = function (f) { return LY0 + (1 - f) / (1 - lo) * (LY1 - LY0); };
      var d = "";
      for (j = 0; j <= 480; j++) {
        var x = -XS + 2 * XS * j / 480;
        d += (j ? "L" : "M") + f2(X(x)) + " " + f2(Y(flux(Math.sqrt(x * x + v.b * v.b), v.k, v.u)));
      }
      out.push(ln("axis", LX0, LY0 - 10, LX0, LY1 + 6), ln("axis", LX0, LY1 + 6, LX1 + 10, LY1 + 6));
      out.push(ln("ref", LX0, Y(1 - m.k2), LX1, Y(1 - m.k2), "stroke-dasharray:4 3"),
        tx("num", LX1 + 4, Y(1 - m.k2) + 4, '<tspan class="it">k</tspan><tspan class="sup" dy="-4">2</tspan>', "start"));
      out.push('<path class="path" d="' + d + '"/>');
      out.push(tx("num", LX0 - 6, Y(1) + 4, "1", "end"),
        tx("lab", LX0, LY0 - 16, (vi ? "ánh sáng" : "light"), "middle"),
        tx("lab", LX1 + 14, LY1 + 10, '<tspan class="it">t</tspan>', "start"));
      out.push(tx("num", LX0 + 4, H - 14, (vi ? "độ sâu ở giữa " : "depth at the middle ") + m[vi ? "depth_vi" : "depth_en"] +
        (vi ? ", thời gian " : ", duration ") + (vi ? m.T14.toFixed(2).replace(".", ",") : m.T14.toFixed(2)) +
        (vi ? " giờ với P = 3 ngày, a/R = 10" : " h for P = 3 d, a/R = 10"), "start"));
      return out.join("");
    },
  };
})());
