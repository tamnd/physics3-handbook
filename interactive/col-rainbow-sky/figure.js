/* B1, chapter 10, fig:col-cone. The Sun at the height h above the horizon; the antisolar point lies h below it.
   The first bow is the ring from 40.6° (violet) to 42.4° (red) about the antisolar point, and the second bow the ring
   from 50.2° (red) to 53.6° (violet), with the dark band between them (sec:col-rainbow). Left: the side view, with
   the line toward the Sun, the line to the antisolar point (under the ground) and the upper edges of the two cones,
   at 42.4° - h and 53.6° - h above the horizon. Right: the sky as the observer sees it, with the angles from the
   antisolar point drawn to scale and the parts of the rings below the horizon cut off. */
phbFigure("col-rainbow-sky", (function () {
  var W = 480, H = 240, GY = 166, EX = 156, EY = 162, LL = 132, CX = 360, S = 2.1;
  var V1 = 40.6, R1 = 42.4, R2 = 50.2, V2 = 53.6, RAD = Math.PI / 180;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ray(c, deg, len) {          // a line from the eye at deg above the horizontal toward the left
    return ln(c, EX, EY, EX - len * Math.cos(deg * RAD), EY - len * Math.sin(deg * RAD));
  }
  function ring(r1, r2, d, op) {       // the ring from r1 to r2 (degrees) about a point d px below the horizon
    var pts = [], k, a, cy = GY + d, R = r2 * S, r = r1 * S;
    if (d >= R) return "";
    var a2 = Math.asin(d / R), a1 = d < r ? Math.asin(d / r) : null;
    for (k = 0; k <= 60; k++) {
      a = a2 + (Math.PI - 2 * a2) * k / 60;
      pts.push(f(CX + R * Math.cos(a)) + "," + f(cy - R * Math.sin(a)));
    }
    if (a1 !== null) {
      for (k = 60; k >= 0; k--) {
        a = a1 + (Math.PI - 2 * a1) * k / 60;
        pts.push(f(CX + r * Math.cos(a)) + "," + f(cy - r * Math.sin(a)));
      }
    }
    return '<polygon class="fill-a" fill-opacity="' + op + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var top = R1 - v.h, top2 = V2 - v.h;
      return { top: top > 0 ? top : null, top2: top2 > 0 ? top2 : null,
        say: top > 0 ? "both" : top2 > 0 ? "second" : "none" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      var d = v.h * S;
      out.push('<rect class="fill-grid" x="0" y="' + GY + '" width="' + W + '" height="' + (H - GY) + '"/>');
      out.push(ln("axis", 8, GY, 228, GY), ln("axis", 244, GY, 474, GY));
      // the side view
      out.push(ln("line", EX, EY, EX + 66 * Math.cos(v.h * RAD), EY - 66 * Math.sin(v.h * RAD)));
      out.push(tx("lab", EX + 8, EY - 66 * Math.sin(v.h * RAD) - 10 - (v.h < 10 ? 6 : 0),
        vi ? "về phía Mặt Trời" : "toward the Sun", "start"));
      out.push(ray("ref", -v.h, 90));
      if (m.top !== null) out.push(ray("path", m.top, LL));
      if (m.top2 !== null) out.push(ray("alt", m.top2, LL));
      out.push('<circle class="dot" cx="' + EX + '" cy="' + EY + '" r="2.6"/>');
      out.push(tx("num", 118, 16, vi ? "nhìn từ bên cạnh" : "from the side"));
      if (m.top !== null) {            // the angle of 42.4° between the line to the antisolar point and the cone
        var ra = 40, p0 = (180 + v.h) * RAD, p1 = (180 - m.top) * RAD;
        var pm = m.top > v.h ? (p1 + Math.PI) / 2 : (Math.PI + p0) / 2;   // in the larger part of the angle
        out.push('<path class="muted" d="M ' + f(EX + ra * Math.cos(p1)) + " " + f(EY - ra * Math.sin(p1)) +
          " A " + ra + " " + ra + " 0 0 0 " + f(EX + ra * Math.cos(p0)) + " " + f(EY - ra * Math.sin(p0)) + '"/>');
        out.push(tx("num", EX + 58 * Math.cos(pm) - 2, EY - 58 * Math.sin(pm) + 4, t.num(R1, 1) + "°", "end"));
      }
      // the sky as seen
      out.push(ring(R2, V2, d, 0.3), ring(V1, R1, d, 0.6));
      if (GY + d < H - 4) {
        out.push('<circle class="dot" cx="' + CX + '" cy="' + f(GY + d) + '" r="2.6"/>');
        if (v.h >= 6) {
          out.push(tx("lab", CX + 6, GY + d + 4, vi ? "điểm đối Mặt Trời" : "antisolar point", "start"));
        }
      }
      if (46.3 - v.h > 5) out.push(tx("lab", CX, GY - (46.3 - v.h) * S + 4, vi ? "dải tối" : "dark band"));
      out.push(tx("lab", 246, GY + 14, vi ? "chân trời" : "horizon", "start"));
      out.push(tx("num", CX, 16, vi ? "như người quan sát thấy" : "as the observer sees it"));
      return out.join("");
    },
  };
})());
