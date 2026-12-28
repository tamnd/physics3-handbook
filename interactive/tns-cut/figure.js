/* F4, chapter 12, fig:tns-mohr. The stress at the surface of the bolt of ex:tns-bolt: sigma_11 = 400 MPa along the
   axis, sigma_22 = 0 and the shear sigma_12 = 150 MPa. Left, a square of the surface, 116 px on a side, with the pull
   drawn to 0.065 px per MPa and the shear as short arrows of one length, and a cut through the middle with its normal
   n at theta from the axis, drawn at the middle. Its traction t = sigma n, drawn in the accent to 0.085 px per MPa
   from a point of the cut, splits into sigma_n along n and tau along the cut, 90 degrees ahead of n (eq:tns-mohr).
   Right, Mohr's circle in a frame of one scale, 0.27 px per MPa, with its centre at 200 MPa and the radius 250 MPa;
   the hollow point is the cut at theta = 0, (400, 150), and the full point the cut of the slider, 2 theta round the
   circle from it. At the start, theta = 30 degrees, it is figs/F4/f4-12-mohr.py: sigma_n = 429.9 MPa and
   tau = -98.2 MPa. */
phbFigure("tns-cut", (function () {
  var W = 410, H = 230, CX = 100, CY = 115, HS = 58, KS = 0.065, KT = 0.085, MX = 250, MS = 0.27;
  var S11 = 400, S22 = 0, S12 = 150, SC = (S11 + S22) / 2, SD = (S11 - S22) / 2;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, head, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + head + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function arc(c, x, y, r, a0, a1) {
    var pts = [], k, u;
    for (k = 0; k <= 32; k++) {
      u = a0 + (a1 - a0) * k / 32;
      pts.push(f(x + r * Math.cos(u)) + "," + f(y - r * Math.sin(u)));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function c0(x) { return Math.abs(x) < 1e-9 ? 0 : x; }
  function cut(theta) {
    var t = theta * Math.PI / 180, c2 = Math.cos(2 * t), s2 = Math.sin(2 * t);
    return [c0(SC + SD * c2 + S12 * s2), c0(-SD * s2 + S12 * c2)];
  }
  var SN = '<tspan class="it">σ</tspan><tspan class="sub" dy="3">n</tspan>';
  var TAU = '<tspan class="it">τ</tspan>', TH = '<tspan class="it">θ</tspan>';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th = Math.max(0, Math.min(180, Number(v.theta))), s = cut(th);
      return { sn: s[0], tau: s[1], say: s[0] > 0 ? "pull" : (s[0] < 0 ? "squeeze" : "none") };
    },
    draw: function (v, m, tr) {
      var vi = tr.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var th = Math.max(0, Math.min(180, Number(v.theta))), t = th * Math.PI / 180, k;
      var n = [Math.cos(t), Math.sin(t)], e = [-Math.sin(t), Math.cos(t)];
      // the square of the surface, its pull and its shear
      out.push('<rect class="ground" x="' + f(CX - HS) + '" y="' + f(CY - HS) + '" width="' + f(2 * HS) +
        '" height="' + f(2 * HS) + '"/>');
      for (k = -1; k <= 1; k += 2) {
        out.push(arrow("vel", "fill-ink head", CX + k * (HS + 8), CY, CX + k * (HS + 8 + KS * S11), CY));
        out.push(arrow("axis", "fill-ink head", CX + k * (HS + 6), CY + k * 12, CX + k * (HS + 6), CY - k * 12));
        out.push(arrow("axis", "fill-ink head", CX - k * 12, CY - k * (HS + 6), CX + k * 12, CY - k * (HS + 6)));
      }
      out.push(tx("num", CX + HS + 8 + KS * S11, CY - 7, tr.num(S11, 0)));
      out.push(tx("num", CX + 17, CY - HS - 3, tr.num(S12, 0), "start"));
      // the cut, with its normal and the angle theta from the axis at the middle
      var h = HS / Math.max(Math.abs(e[0]), Math.abs(e[1]));
      out.push(ln("line", CX - h * e[0], CY + h * e[1], CX + h * e[0], CY - h * e[1]));
      out.push(ln("ref", CX, CY, CX + 30, CY));
      out.push(arrow("alt", "fill-ink head", CX, CY, CX + 26 * n[0], CY - 26 * n[1]));
      out.push(tx("lab vel", CX + 35 * n[0], CY - 35 * n[1] + 4, "n̂"));
      if (th >= 8) {
        out.push(arc("muted", CX, CY, 11, 0, t));
        out.push(tx("lab", CX + 18 * Math.cos(t / 2), CY - 18 * Math.sin(t / 2) + 4, TH));
      }
      // the traction and its two parts, drawn from a point of the cut on the side to which the shear points,
      // so that they keep clear of the normal
      var tv = [S11 * n[0] + S12 * n[1], S12 * n[0] + S22 * n[1]], sg = m.tau < 0 ? -1 : 1;
      var d = 0.5 * h, qx, qy, tx2, ty2;
      do {
        qx = CX + d * sg * e[0]; qy = CY - d * sg * e[1]; tx2 = qx + KT * tv[0]; ty2 = qy - KT * tv[1]; d -= 2;
      } while (d > 0 && Math.max(Math.abs(tx2 - CX), Math.abs(ty2 - CY)) > HS - 5);
      var parts = [[m.sn, n, SN], [m.tau, e, TAU]];
      parts.forEach(function (p, j) {
        var px = qx + KT * p[0] * p[1][0], py = qy - KT * p[0] * p[1][1];
        if (Math.abs(p[0]) * KT < 3) return;
        out.push(ln("ref", tx2, ty2, px, py));
        out.push(arrow("line", "fill-ink head", qx, qy, px, py));
        if (Math.abs(p[0]) * KT >= 12) {
          // the name of sigma_n on the side towards the middle, that of tau on the side away from the traction
          // unless that puts sigma_n on the normal and the angle at the middle: then by the head of its arrow, away from the traction
          var o = j === 0 ? e : n, sd = j === 0 ? -10 * sg : (m.sn > 0 ? -10 : 10);
          var lx = qx + KT * p[0] * p[1][0] / 2 + sd * o[0], ly = qy - KT * p[0] * p[1][1] / 2 - sd * o[1];
          if (j === 0 && Math.hypot(lx - CX, ly - CY) < 32) {
            var ps = p[0] > 0 ? 1 : -1;
            lx = px + 7 * ps * n[0] - 8 * sg * e[0]; ly = py - 7 * ps * n[1] + 8 * sg * e[1];
          }
          out.push(tx("lab", lx, ly + 4, p[2]));
        }
      });
      out.push(arrow("force", "fill-a head", qx, qy, tx2, ty2));
      var tn = Math.sqrt(tv[0] * tv[0] + tv[1] * tv[1]);
      out.push(tx("lab vel", tx2 + 9 * tv[0] / tn, ty2 - 9 * tv[1] / tn + 4, "t"));
      // Mohr's circle: the frame, one scale on both axes
      function X(s) { return MX + MS * s; }
      function Y(s) { return CY - MS * s; }
      out.push(arrow("axis", "fill-ink head", X(-100), CY, X(540), CY));
      out.push(arrow("axis", "fill-ink head", MX, Y(-300), MX, Y(310)));
      [-50, 200, 450].forEach(function (s) {
        out.push(ln("tick", X(s), CY - 3, X(s), CY + 3));
        var an = s < 0 ? "end" : (s > 300 ? "start" : "middle"), dx = s < 0 ? -3 : (s > 300 ? 3 : 0);
        out.push(tx("num", X(s) + dx, CY + 13, tr.num(s, 0).replace("-", "\u2212"), an));
      });
      [-250, 250].forEach(function (s) {
        out.push(ln("tick", MX - 3, Y(s), MX + 3, Y(s)));
        out.push(tx("num", MX - 5, Y(s) + 3.5, tr.num(s, 0).replace("-", "\u2212"), "end"));
      });
      out.push(tx("lab", X(540), CY - 7, SN, "end"), tx("lab", MX + 7, Y(310) + 8, TAU, "start"));
      out.push(tx("num", W - 6, 14, vi ? "đơn vị MPa" : "in MPa", "end"));
      var R = Math.sqrt(SD * SD + S12 * S12), a0 = Math.atan2(S12, SD), a1 = Math.atan2(m.tau, m.sn - SC);
      out.push('<circle class="path" cx="' + f(X(SC)) + '" cy="' + f(CY) + '" r="' + f(MS * R) + '"/>');
      out.push(ln("axis", X(SC), CY, X(S11), Y(S12)), ln("axis", X(SC), CY, X(m.sn), Y(m.tau)));
      if (th >= 4) {
        out.push(arc("muted", X(SC), CY, 26, a0, a0 - 2 * t));
        var am = a0 - t;
        out.push(tx("lab", X(SC) + 37 * Math.cos(am), CY - 37 * Math.sin(am) + 4, "2" + TH));
      }
      out.push('<circle class="dot" cx="' + f(X(SC)) + '" cy="' + f(CY) + '" r="1.6"/>');
      out.push('<circle class="body" cx="' + f(X(S11)) + '" cy="' + f(Y(S12)) + '" r="3"/>');
      out.push(tx("num", X(S11) + 7, Y(S12) - 4, TH + " = 0", "start"));
      out.push('<circle class="dot-a" cx="' + f(X(m.sn)) + '" cy="' + f(Y(m.tau)) + '" r="3.5"/>');
      return out.join("");
    },
  };
})());
