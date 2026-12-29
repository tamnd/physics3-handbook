/* Q2, chapter 13, fig:tdp-pulses. A pulse with the angle a, a wait in which the arrow runs along by the angle r, and a second pulse with
   the angle b, all in degrees, in the turning frame. The pulses turn around the weak field (the x axis), the wait turns around the
   z axis. p is the probability of the state 2 at the end. */
phbFigure("tdp-pulses", (function () {
  var W = 440, HT = 226, PI = Math.PI, R = 80, TU = 25 * PI / 180, LI = 20 * PI / 180, X0 = 130, Y0 = 112;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  /* the place of p on the page: x comes to the reader, y goes to the right, z up; far(p) is the distance in front of the page */
  function far(p) { return p[0] * Math.cos(TU) - p[1] * Math.sin(TU); }
  function put(p) {
    return [X0 + R * (p[0] * Math.sin(TU) + p[1] * Math.cos(TU)), Y0 - R * (p[2] * Math.cos(LI) - far(p) * Math.sin(LI))];
  }
  /* turn p around the unit vector n by the angle a */
  function turn(p, n, a) {
    var c = Math.cos(a), s = Math.sin(a), k = (n[0] * p[0] + n[1] * p[1] + n[2] * p[2]) * (1 - c);
    return [p[0] * c + (n[1] * p[2] - n[2] * p[1]) * s + n[0] * k, p[1] * c + (n[2] * p[0] - n[0] * p[2]) * s + n[1] * k,
      p[2] * c + (n[0] * p[1] - n[1] * p[0]) * s + n[2] * k];
  }
  /* a way on the ball in class c: thick in front, dashed behind; the way of the wait (class ref) is thicker than the equator */
  function way(c, pts) {
    var out = [], run = [pts[0]], front = null, i, g;
    function end() {
      if (run.length > 1) {
        out.push('<polyline class="' + c + '" fill="none" stroke-width="' + (c === "ref" ? front ? 4 : 2 : front ? 2 : 1) + '"' + (front ? "" : ' stroke-dasharray="3 3"') +
          ' points="' + run.map(function (p) { p = put(p); return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>');
      }
    }
    for (i = 1; i < pts.length; i++) {
      g = far(pts[i]) > -0.02;
      if (front !== null && g !== front) { end(); run = [run[run.length - 1]]; }
      front = g; run.push(pts[i]);
    }
    end();
    return out.join("");
  }
  /* an arrow from the centre to p, with its head */
  function arrow(c, head, p) {
    var a = [X0, Y0], b = put(p), x = b[0] - a[0], y = b[1] - a[1], l = Math.sqrt(x * x + y * y), h = Math.min(9, l), s;
    if (l < 2) return '<circle class="' + head + '" cx="' + f(b[0]) + '" cy="' + f(b[1]) + '" r="3"/>';
    x /= l; y /= l; s = 3.5;
    return '<line class="' + c + '" stroke-width="2" x1="' + f(a[0]) + '" y1="' + f(a[1]) + '" x2="' + f(b[0] - x * h * 0.8) + '" y2="' + f(b[1] - y * h * 0.8) + '"/>' +
      '<polygon class="' + head + ' head" points="' + f(b[0]) + "," + f(b[1]) + " " + f(b[0] - x * h - y * s) + "," + f(b[1] - y * h + x * s) + " " +
      f(b[0] - x * h + y * s) + "," + f(b[1] - y * h - x * s) + '"/>';
  }
  function ball() {
    var out = ['<circle class="axis" fill="none" cx="' + X0 + '" cy="' + Y0 + '" r="' + R + '"/>'], i, a, b, u, v;
    for (i = 0; i < 72; i++) {
      a = [Math.cos(i * PI / 36), Math.sin(i * PI / 36), 0]; b = [Math.cos((i + 1) * PI / 36), Math.sin((i + 1) * PI / 36), 0];
      u = put(a); v = put(b);
      out.push(ln(far(a) + far(b) > 0 ? "ref" : "grid", u[0], u[1], v[0], v[1]));
    }
    a = put([0, 0, 1]); b = put([0, 0, -1]);
    out.push(ln("grid", a[0], a[1], b[0], b[1]));
    out.push(tx("lab", a[0], Y0 - R - 6, "1"), tx("lab", b[0], Y0 + R + 14, "2"));
    return out.join("");
  }
  var X = [1, 0, 0], Z = [0, 0, 1];
  function steps(v) {
    var p = turn(Z, X, v.a * PI / 180), q = turn(p, Z, v.r * PI / 180);
    return [Z, p, q, turn(q, X, v.b * PI / 180)];
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var p = (1 - steps(v)[3][2]) / 2;
      p = Math.min(1, Math.max(0, p));
      return { p: p, say: p > 0.99 ? "over" : p < 0.01 ? "back" : Math.abs(p - 0.5) < 0.01 ? "half" : "some" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi", s = steps(v), i, k, y, pts;
      var part = [[s[0], X, v.a, "line"], [s[1], Z, v.r, "ref"], [s[2], X, v.b, "line"]];
      var name = vi ? ["xung thứ nhất", "chờ", "xung thứ hai"] : ["first pulse", "wait", "second pulse"];
      out.push(ball(), arrow("path", "fill-a", [1.3, 0, 0]));
      for (i = 0; i < 3; i++) {
        y = 46 + 30 * i;
        out.push('<line class="' + part[i][3] + '" stroke-width="' + (i === 1 ? 4 : 2) + '" x1="262" y1="' + y + '" x2="286" y2="' + y + '"/>');
        out.push(tx("lab", 294, y + 4, name[i], "start"), tx("num", 428, y + 4, t.num(part[i][2], 0) + "\u00b0", "end"));
        if (part[i][2] && Math.sqrt(1 - Math.pow(part[i][0][0] * part[i][1][0] + part[i][0][2] * part[i][1][2], 2)) > 0.01) {
          pts = [];
          for (k = 0; k <= 60; k++) pts.push(turn(part[i][0], part[i][1], part[i][2] * PI / 180 * k / 60));
          out.push(way(part[i][3], pts));
        }
      }
      out.push(arrow("line", "fill-ink", s[3]));
      out.push(tx("lab", 262, 146, vi ? "xác suất lúc cuối" : "probability at the end", "start"));
      for (i = 0; i < 2; i++) {
        y = 158 + 24 * i; k = i ? m.p : 1 - m.p;
        out.push(tx("num", 262, y + 12, i + 1, "start"));
        out.push('<rect class="fill-soft" x="276" y="' + y + '" width="110" height="15"/>');
        out.push('<rect class="' + (i ? "fill-a" : "fill-ink") + '" x="276" y="' + y + '" width="' + f(110 * k) + '" height="15"/>');
        out.push(tx("num", 428, y + 12, t.num(k, 2), "end"));
      }
      return out.join("");
    },
  };
})());
