/* M1, chapter 13, fig:turntable-paths. A ball thrown from the centre of a merry-go-round of radius R = 2.0 m at
   v = 3.0 m/s toward a friend on the rim, as figs/M1/m1-13-turntable-paths.py with mgr_ground() and mgr_rotating()
   of _m1_13.py: on the ground the ball moves on a straight line, (v t, 0); in the frame of the merry-go-round, which
   turns anticlockwise at the rate Omega, the same point is turned back by Omega t. The flight takes T = R/v = 0.667 s.
   The reader sets Omega and the time as a fraction of the flight. The dots are at the eighths of the flight. 40 px for
   a metre. At the start values (Omega = 1.0 rad/s, the whole flight) the picture is the still picture: the friend
   turns 38.2 degrees, and the ball lands 1.33 m from the friend. */
phbFigure("turntable-paths", (function () {
  var W = 450, H = 232, R = 2, V = 3, TF = R / V, S = 40, CY = 112, XS = [110, 310], N = 8;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ground(t) { return [V * t, 0]; }
  function turned(t, w) { var a = -w * t, p = ground(t); return [p[0] * Math.cos(a), p[0] * Math.sin(a)]; }
  function P(cx, p) { return [cx + S * p[0], CY - S * p[1]]; }
  // an arc of radius r (m) about (cx, CY) from the angle a0 to a1 (rad), with a head at the end a1 (and at a0 if two)
  function arc(cx, r, a0, a1, two) {
    var n = 40, pts = [];
    for (var i = 0; i <= n; i++) {
      var a = a0 + (a1 - a0) * i / n;
      pts.push(f(cx + S * r * Math.cos(a)) + "," + f(CY - S * r * Math.sin(a)));
    }
    var out = '<polyline class="line" points="' + pts.join(" ") + '"/>';
    function head(a, dir) {
      var x = cx + S * r * Math.cos(a), y = CY - S * r * Math.sin(a), tx_ = -Math.sin(a) * dir, ty = -Math.cos(a) * dir;
      var bx = x - 6 * tx_, by = y - 6 * ty;
      return '<polygon class="vel head" points="' + f(x) + "," + f(y) + " " + f(bx - 3 * ty) + "," + f(by + 3 * tx_) + " " +
        f(bx + 3 * ty) + "," + f(by - 3 * tx_) + '"/>';
    }
    var sg = a1 > a0 ? 1 : -1;
    return out + head(a1, sg) + (two ? head(a0, -sg) : "");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ang = v.w * TF;
      return { w: v.w, s: v.s, time: v.s * TF, ang: ang * 180 / Math.PI, arc: R * ang,
        say: v.w === 0 ? "still" : "turns" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      var tnow = v.s * TF, xa = XS[0], xb = XS[1], fa = v.w * tnow;
      XS.forEach(function (cx) {
        out.push('<circle class="ground" cx="' + cx + '" cy="' + CY + '" r="' + S * R + '"/>');
        out.push('<circle class="dot" cx="' + cx + '" cy="' + CY + '" r="1.6"/>');
      });
      // (a) the frame of the ground
      if (v.w > 0) {
        out.push(arc(xa, R + 0.25, 95 * Math.PI / 180, 145 * Math.PI / 180));
        var lo = P(xa, [(R + 0.4) * Math.cos(2.1), (R + 0.4) * Math.sin(2.1)]);
        out.push(tx("lab", lo[0], lo[1], '<tspan font-weight="700">\u03a9</tspan>', "end"));
      }
      var e = P(xa, ground(TF));
      out.push('<line class="ref" x1="' + xa + '" y1="' + CY + '" x2="' + f(e[0]) + '" y2="' + f(e[1]) + '"/>');
      for (i = 0; i <= N; i++) { var p = P(xa, ground(TF * i / N)); out.push('<circle class="dot-a" cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="2.2"/>'); }
      var f0 = P(xa, [R, 0]), f1 = P(xa, [R * Math.cos(fa), R * Math.sin(fa)]);
      if (S * R * fa >= 14) { out.push(arc(xa, R, 0, fa)); }   // an arc shorter than 14 px is all head
      out.push('<circle class="body" cx="' + f(f0[0]) + '" cy="' + f(f0[1]) + '" r="3"/>');
      out.push('<circle class="dot" cx="' + f(f1[0]) + '" cy="' + f(f1[1]) + '" r="3.4"/>');
      out.push(tx("lab", f1[0] + 5, f1[1] - 6, vi ? "bạn" : "friend", "start"));
      var ba = P(xa, ground(tnow));
      out.push('<circle class="planet" cx="' + f(ba[0]) + '" cy="' + f(ba[1]) + '" r="4.5"/>');
      out.push(tx("num", xa, H - 6, vi ? "(a) hệ quy chiếu mặt đất" : "(a) frame of the ground"));
      // (b) the frame of the merry-go-round
      var pts = [];
      for (i = 0; i <= 60; i++) { var q = P(xb, turned(TF * i / 60, v.w)); pts.push(f(q[0]) + "," + f(q[1])); }
      out.push('<polyline class="ref" points="' + pts.join(" ") + '"/>');
      for (i = 0; i <= N; i++) { var d = P(xb, turned(TF * i / N, v.w)); out.push('<circle class="dot-a" cx="' + f(d[0]) + '" cy="' + f(d[1]) + '" r="2.2"/>'); }
      var g0 = P(xb, [R, 0]);
      out.push('<circle class="dot" cx="' + f(g0[0]) + '" cy="' + f(g0[1]) + '" r="3.4"/>');
      out.push(tx("lab", g0[0] + 5, g0[1] - 6, vi ? "bạn" : "friend", "start"));
      if (S * m.arc >= 20) {   // the arc with two heads and its length, from 0.5 m
        var land = -v.w * TF;
        out.push(arc(xb, R + 0.2, land, 0, true));
        var lp = P(xb, [(R + 0.32) * Math.cos(land / 2), (R + 0.32) * Math.sin(land / 2)]);
        out.push(tx("lab", lp[0], lp[1] + 4, t.num(m.arc, 2) + " m", "start"));
      }
      var bb = P(xb, turned(tnow, v.w));
      out.push('<circle class="planet" cx="' + f(bb[0]) + '" cy="' + f(bb[1]) + '" r="4.5"/>');
      out.push(tx("num", xb, H - 6, vi ? "(b) hệ quy chiếu đu quay" : "(b) frame of the merry-go-round"));
      return out.join("");
    },
  };
})());
