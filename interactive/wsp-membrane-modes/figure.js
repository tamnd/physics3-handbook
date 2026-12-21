/* M2, chapter 11, fig:wsp-membrane-modes. A mode of a membrane in space, drawn at the phase omega t of its swing:
   z = A Z(x, y) cos(omega t). The rectangle is 0.40 m by 0.30 m with Z = sin(m pi x/L_x) sin(n pi y/L_y)
   (eq:wsp-rect-modes); the circle has Z = J_m(j_mn r/R) cos(m (theta - phi)), with m nodal diameters and n nodal
   circles, the rim counted (Section 11.2). J_m is its power series (60 terms) and j_mn its n-th positive zero, found
   by a scan in steps of 0.01 and bisection, as in figs/M2/_m2_11d.py. The surface is filled cell by cell from back to
   front, red where it is above the rest plane and grey where it is below, darker where it faces away from the light;
   the nodal lines, which never move, are red dashes. A rectangle has no mode with m = 0, so there m = 0 shows m = 1.
   The frequencies are those of the drums of ex:wsp-rect-frequencies and ex:wsp-drum-lowest: v = sqrt(S/sigma) with
   S = 2000 N/m and sigma = 0.35 kg/m^2, and R = 0.15 m for the circle. At the start values the drawing is panel (a)
   of the still picture, figs/M2/m2-11-membrane-modes.py; the shape 1 with (1, 1) gives panel (b). */
phbFigure("wsp-membrane-modes", (function () {
  var LX = 0.40, LY = 0.30, RD = 0.15, V = Math.sqrt(2000 / 0.35), PHI = -30 * Math.PI / 180;
  var W = 340, H = 236, CX = 170, CY = 112, NX = 24, NY = 18, NR = 12, NT = 48;
  var LIGHT = (function () { var l = [-0.4, -0.6, 0.7], n = Math.hypot(l[0], l[1], l[2]); return l.map(function (x) { return x / n; }); })();

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  // the camera of phb.figlib.space: the eye direction, and the screen axes right and up
  function camera(az, el, target, sc) {
    az *= Math.PI / 180; el *= Math.PI / 180;
    var eye = [Math.cos(el) * Math.cos(az), Math.cos(el) * Math.sin(az), Math.sin(el)];
    var rn = Math.hypot(eye[0], eye[1]), right = [-eye[1] / rn, eye[0] / rn, 0], up = cross(eye, right);
    return {
      eye: eye,
      xy: function (p) {
        var q = [p[0] - target[0], p[1] - target[1], p[2] - target[2]];
        return f(CX + sc * dot(q, right)) + "," + f(CY - sc * dot(q, up));
      },
    };
  }
  // J_m(x) by its power series, and the first n positive zeros of J_m
  function besselJ(m, x) {
    var term = 1, k, s;
    for (k = 1; k <= m; k++) term *= x / 2 / k;
    s = term;
    for (k = 1; k < 60; k++) { term *= -(x / 2) * (x / 2) / (k * (k + m)); s += term; }
    return s;
  }
  var ZC = {};
  function zeros(m, count) {
    if (ZC[m] && ZC[m].length >= count) return ZC[m];
    var out = [], x = 0.3, f0 = besselJ(m, x), x1, f1, a, b, c, i;
    while (out.length < count) {
      x1 = x + 0.01; f1 = besselJ(m, x1);
      if (f0 * f1 < 0) {
        a = x; b = x1;
        for (i = 0; i < 60; i++) {
          c = 0.5 * (a + b);
          if (besselJ(m, a) * besselJ(m, c) <= 0) b = c; else a = c;
        }
        out.push(0.5 * (a + b));
      }
      x = x1; f0 = f1;
    }
    ZC[m] = out;
    return out;
  }
  function rectF(m, n) { return V / 2 * Math.hypot(m / LX, n / LY); }

  // the cells of the surface, painted from back to front; each cell is [depth, corners, height of its middle, edges
  // that lie on nodal lines]
  function paint(out, cells, cam) {
    cells.sort(function (a, b) { return a[0] - b[0]; });
    cells.forEach(function (c) {
      var q = c[1], s = q.map(cam.xy).join(" ");
      // the normal from the two diagonals, so that a cell at the centre of the circle (a triangle) has one too
      var nrm = cross([q[2][0] - q[0][0], q[2][1] - q[0][1], q[2][2] - q[0][2]],
        [q[3][0] - q[1][0], q[3][1] - q[1][1], q[3][2] - q[1][2]]);
      var nn = Math.hypot(nrm[0], nrm[1], nrm[2]) || 1;
      if (nrm[2] < 0) nn = -nn;
      var b = Math.max(0, dot(nrm, LIGHT) / nn), k = 0.92 - 0.67 * Math.pow(b, 1.5);
      out.push('<polygon class="bg" points="' + s + '"/>');
      out.push('<polygon class="' + (c[2] >= 0 ? "fill-a" : "fill-ink") + '" fill-opacity="' + f(1 - k) +
        '" points="' + s + '"/>');
      c[3].forEach(function (e) {
        out.push('<polyline class="path" stroke-width="1.3" stroke-dasharray="3 2" points="' + cam.xy(e[0]) + " " +
          cam.xy(e[1]) + '"/>');
      });
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.n, m = v.m;
      if (v.shape < 0.5) {
        var me = Math.max(m, 1), fr = rectF(me, n);
        return { m: me, n: n, nx: me - 1, ny: n - 1, cells: me * n, ratio: fr / rectF(1, 1), f: fr,
          say: m === 0 ? "rect0" : (m === 1 && n === 1 ? "rectlow" : "rect") };
      }
      var j = zeros(m, n)[n - 1], j01 = zeros(0, 1)[0];
      return { m: m, n: n, j: j, ratio: j / j01, f: j * V / (2 * Math.PI * RD),
        say: m === 0 && n === 1 ? "circlelow" : "circle" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], cells = [], i, k;
      var c = Math.cos(v.wt * Math.PI / 180), sgn = Math.abs(c) < 1e-9 ? 1 : c, mm = m.m, nn = m.n, cam, name;
      function cell(q, zmid, edges) {
        var d = (dot(q[0], cam.eye) + dot(q[1], cam.eye) + dot(q[2], cam.eye) + dot(q[3], cam.eye)) / 4;
        cells.push([d, q, zmid * sgn, edges]);
      }
      if (v.shape < 0.5) {
        cam = camera(-60, 32, [LX / 2, LY / 2, 0], 500);
        var Z = function (x, y) { return 0.10 * c * Math.sin(mm * Math.PI * x / LX) * Math.sin(nn * Math.PI * y / LY); };
        var P = function (x, y) { return [x, y, Z(x, y)]; };
        out.push('<polygon class="muted" points="' + [[0, 0, 0], [LX, 0, 0], [LX, LY, 0], [0, LY, 0]].map(cam.xy).join(" ") +
          '"/>');
        for (i = 0; i < NX; i++) {
          for (k = 0; k < NY; k++) {
            var x0 = LX * i / NX, x1 = LX * (i + 1) / NX, y0 = LY * k / NY, y1 = LY * (k + 1) / NY, ed = [];
            // the left edge lies on a nodal line x = L_x j/m, the lower edge on one y = L_y j/n
            if (i > 0 && (i * mm) % NX === 0) ed.push([[x0, y0, 0], [x0, y1, 0]]);
            if (k > 0 && (k * nn) % NY === 0) ed.push([[x0, y0, 0], [x1, y0, 0]]);
            var zm = Math.sin(mm * Math.PI * (x0 + x1) / 2 / LX) * Math.sin(nn * Math.PI * (y0 + y1) / 2 / LY);
            cell([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], zm, ed);
          }
        }
        paint(out, cells, cam);
        out.push('<polyline class="line" stroke-width="0.9" points="' + [[0, 0, 0], [LX, 0, 0], [LX, LY, 0]].map(cam.xy).join(" ") +
          '"/>');
        name = t.lang === "vi" ? "hình chữ nhật" : "rectangle";
      } else {
        cam = camera(-60, 28, [0, 0, 0], 120);
        var js = zeros(mm, nn), jn = js[nn - 1], top = 0, rs = [], rk = {};
        for (i = 0; i <= 200; i++) top = Math.max(top, Math.abs(besselJ(mm, jn * i / 200)));
        // the radii of the cells: even steps and the inner nodal circles
        for (i = 0; i <= NR; i++) rk[f(i / NR)] = i / NR;
        for (i = 0; i < nn - 1; i++) rk[f(js[i] / jn)] = js[i] / jn;
        Object.keys(rk).forEach(function (key) { rs.push(rk[key]); });
        rs.sort(function (a, b) { return a - b; });
        var ZR = function (r, th) { return besselJ(mm, jn * r) * Math.cos(mm * (th - PHI)) / top; };
        var Q = function (r, th) { return [r * Math.cos(th), r * Math.sin(th), 0.28 * c * ZR(r, th)]; };
        var ring = function (r, z) {
          var p = [];
          for (var a = 0; a <= 96; a++) p.push(cam.xy([r * Math.cos(Math.PI * a / 48), r * Math.sin(Math.PI * a / 48), z]));
          return p.join(" ");
        };
        out.push('<polyline class="muted" points="' + ring(1, 0) + '"/>');
        for (i = 0; i + 1 < rs.length; i++) {
          for (k = 0; k < NT; k++) {
            var r0 = rs[i], r1 = rs[i + 1], t0 = PHI + 2 * Math.PI * k / NT, t1 = PHI + 2 * Math.PI * (k + 1) / NT, eg = [];
            // the edge at the angle t0 lies on a nodal diameter when m k/12 is odd; the inner edge on a nodal circle
            if (mm > 0 && (mm * k) % 12 === 0 && ((mm * k) / 12) % 2 === 1) {
              eg.push([[r0 * Math.cos(t0), r0 * Math.sin(t0), 0], [r1 * Math.cos(t0), r1 * Math.sin(t0), 0]]);
            }
            if (i > 0 && Math.abs(besselJ(mm, jn * r0)) < 1e-9) {
              eg.push([[r0 * Math.cos(t0), r0 * Math.sin(t0), 0], [r0 * Math.cos(t1), r0 * Math.sin(t1), 0]]);
            }
            cell([Q(r0, t0), Q(r1, t0), Q(r1, t1), Q(r0, t1)], ZR((r0 + r1) / 2, (t0 + t1) / 2), eg);
          }
        }
        paint(out, cells, cam);
        var front = [];
        for (i = 0; i <= 60; i++) {
          var a = (210 + 180 * i / 60) * Math.PI / 180;
          front.push(cam.xy([Math.cos(a), Math.sin(a), 0]));
        }
        out.push('<polyline class="line" stroke-width="0.9" points="' + front.join(" ") + '"/>');
        name = t.lang === "vi" ? "hình tròn" : "circle";
      }
      out.push(tx("lab", W / 2, H - 8, name + ", (" + mm + ", " + nn + ")"));
      return out.join("");
    },
  };
})());
