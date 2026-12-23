/* F1, chapter 8, fig:bio-opening. The resting power of the 422 mammals of AnAge (data/F1/mammal-bmr) against their
   mass on log axes, as figs/F1/f1-08-opening.py: log10 of the mass in kg and of the power in W, to three decimals.
   The line in the accent is Kleiber's law P = C m^(3/4) with C = 3.475 W, the mean of P/m^(3/4) of Kleiber's 13
   groups (data/F1/kleiber-1932, figs/F1/_f1_08.py); the dotted line has the slope 1 through the person. The reader
   sets the mass m from 10 g to 5 t through log10(m/kg). A ring marks m on the line of Kleiber, and a smaller ring
   the dot of the nearest of 11 named mammals of the data, in log10 of the mass. The model gives the power at rest by
   Kleiber's law, the power for each kilogram, the heart rate by Brody's law, f = 217/min (m/kg)^(-0.27)
   (eq:bio-heart-rate), and the dry food of a day as exr:bio-mouse-food: a mean power of 3 times the power at rest,
   and 15 kJ for each gram of dry food. At the start value, 20 g, the graph is the still picture with the rings on
   the line and on the house mouse. */
phbFigure("bio-mouse-elephant", (function () {
  var W = 420, H = 290, X0 = 56, X1 = 400, YT = 24, YB = 250, XR = [-3, 4], YR = [-2, 4];
  // log10(m/kg) and log10(P/W) of the 422 mammals of data/F1/mammal-bmr/extract/bmr.csv, in its order
  var LM = [1.585, -1.377, -1.256, -1.854, 0.450, 0.759, 2.512, 0.669, -1.424, -1.026, -1.588, -1.333, -1.602,
    -1.175, 1.541, -1.658, -0.039, -0.151, -1.674, -1.548, -1.623, 1.155, -0.686, 0.303, -1.336, -1.154, -1.024,
    -0.347, -2.143, 0.107, 0.141, 0.008, -1.680, 2.540, -0.365, -1.354, 0.609, -0.721, -0.603, -0.591, -0.465, 2.610,
    1.006, 0.888, -0.463, 1.332, 0.420, -0.947, -1.827, -0.194, -0.956, -1.188, 0.937, 0.736, 1.826, -1.708, -1.821,
    0.332, 0.045, 0.657, -0.523, -0.360, -0.027, 0.603, 0.516, 1.026, -1.310, -0.671, 2.293, 0.227, -0.437, -1.479,
    -1.932, -1.967, -2.161, -0.882, -1.103, -2.201, -0.917, 0.962, -0.620, 0.046, -1.429, -1.041, 0.585, 0.429,
    0.533, -1.000, 0.123, -0.243, 0.251, -0.024, 0.843, -1.143, -1.532, -1.246, 0.095, 0.454, -1.218, -0.976, -1.199,
    -1.425, -1.423, -1.321, -0.505, -0.934, -0.142, -0.052, 0.470, -1.344, -1.302, -1.333, -1.310, -1.276, 3.565,
    -1.757, 1.429, -1.876, 2.249, 0.837, -0.085, 0.084, 0.477, 0.375, -0.583, 0.913, 0.354, -1.201, -0.950, -0.770,
    -0.766, -1.205, -0.492, -0.284, 0.230, 0.390, -0.111, -2.161, -0.706, -0.714, -0.973, -1.527, -1.527, -1.249,
    -0.965, -1.171, -0.758, -2.018, -1.416, 1.104, -0.780, -1.053, -0.638, -0.934, -0.400, -0.214, -1.452, 0.205,
    1.732, 1.845, 1.535, 1.421, -0.046, 1.053, -0.702, -0.369, 0.191, -0.144, -1.125, -0.857, -0.096, 2.000, 0.425,
    0.832, 2.061, -1.396, 1.437, -1.097, 1.021, 0.556, 0.005, 0.205, 0.362, 0.479, 0.402, -0.547, 1.000, -0.090,
    0.942, 0.973, -0.900, 0.681, 1.472, 1.455, -1.409, 0.095, -1.932, 0.632, 1.202, 0.561, -0.914, 0.633, 0.423,
    -0.015, -0.036, 1.043, 1.826, -1.188, -0.966, -0.474, -1.203, -1.959, -1.351, -1.357, -2.119, -1.602, -1.660,
    -1.359, -1.488, -1.317, -1.484, -1.418, -1.606, -1.190, -1.750, -1.963, -1.039, -0.983, -2.097, -1.745, -1.629,
    -0.901, -0.648, -1.668, -1.565, -0.039, -1.578, -2.237, -2.432, -1.924, -1.602, -2.301, -0.358, 1.486, -1.028,
    0.630, -1.662, 0.565, 0.594, -1.883, -1.796, -0.751, -0.591, -0.949, -0.180, -1.215, -1.491, 0.053, -0.963,
    -1.710, -0.700, -0.812, 1.791, -0.010, -1.719, 1.505, 0.013, 1.681, 0.336, -0.003, 0.119, -0.991, 1.826, 1.991,
    1.702, 2.140, 1.103, 0.516, -0.345, -0.651, 1.312, 0.362, -0.158, -0.190, -0.014, -2.081, -2.071, -1.717, -1.328,
    -1.688, -1.678, -1.652, -1.688, -1.921, -1.480, 0.057, -0.888, -0.682, -0.813, 0.675, -1.668, -0.124, 0.623,
    1.438, 1.455, -1.504, -1.475, -1.075, -1.328, -2.041, -2.056, -1.975, -2.149, -1.660, -1.991, -1.511, -0.217,
    0.019, 0.365, 1.655, 0.391, 0.064, 0.685, -0.303, 0.525, 0.898, -1.366, -0.066, -0.250, -0.283, -0.223, -0.712,
    -0.594, -0.441, 0.010, -1.240, 1.571, 0.924, 1.929, 0.982, -1.119, -0.963, -0.684, -0.932, -1.104, -2.046,
    -1.402, -0.836, -2.108, -1.167, -0.648, -0.077, 0.787, -1.319, -0.205, -0.357, -1.921, -1.197, -0.369, 0.432,
    -2.000, -0.797, -1.796, -1.686, -2.108, -2.076, -2.284, -2.041, -2.387, -2.013, -2.284, -0.899, -0.874, -0.620,
    0.628, -0.205, -1.426, -1.670, -2.620, -1.401, -0.071, 2.130, -0.163, 0.464, -0.706, -1.876, 0.589, 0.544,
    -1.254, -1.307, -1.048, -0.658, -2.000, -0.762, -1.061, 2.150, 0.954, -0.187, -0.878, -0.845, -1.011, -0.491,
    0.064, 0.208, 2.224, 2.653, 0.300, -0.910, -0.532, -0.575, -0.584, 0.556, 0.248, 0.248, 0.661, 0.064, -0.620,
    -0.903, -0.277, 0.241, 1.074, -1.583];
  var LP = [1.791, -0.588, -0.620, -1.076, 0.777, 0.690, 2.458, 1.059, -0.171, -0.292, -0.851, -0.599, -0.724,
    -0.455, 1.707, -0.983, 0.398, 0.277, -0.428, -0.438, -0.578, 1.105, -0.136, 0.489, -0.445, -0.220, -0.213,
    -0.082, -1.022, 0.549, 0.554, 0.496, -0.463, 2.487, 0.331, -0.688, 0.682, -0.072, -0.015, -0.071, 0.077, 2.352,
    1.288, 1.333, -0.018, 1.666, 0.528, -0.367, -0.620, 0.328, -0.223, -0.507, 1.285, 0.930, 2.051, -0.824, -0.987,
    0.494, 0.232, 0.654, 0.037, 0.117, 0.446, 0.590, 0.710, 1.231, -0.211, -0.042, 2.362, 0.780, 0.097, -0.606,
    -0.780, -0.845, -0.951, -0.379, -0.456, -0.785, -0.214, 1.185, -0.197, 0.373, -0.582, -0.585, 1.022, 0.939,
    0.668, -0.358, 0.476, 0.176, 0.497, 0.354, 0.901, -0.310, -0.712, -0.338, 0.520, 0.724, -0.450, -0.287, -0.389,
    -0.609, -0.690, -0.470, 0.150, -0.125, 0.450, 0.353, 0.833, -0.613, -0.519, -0.538, -0.541, -0.499, 3.369,
    -0.777, 1.993, -0.947, 2.217, 1.136, 0.287, 0.386, 0.775, 0.627, 0.081, 0.839, 0.701, -0.237, -0.273, -0.545,
    -0.117, -0.429, 0.168, 0.343, 0.622, 0.614, 0.171, -1.367, -0.114, -0.196, 0.007, -0.625, -0.889, -0.583, -0.343,
    -0.383, -0.178, -0.785, -0.648, 1.502, -0.241, -0.367, -0.128, -0.420, -0.073, 0.352, -0.893, 0.588, 2.074,
    1.918, 1.505, 1.565, 0.473, 1.120, -0.007, -0.077, 0.505, 0.093, -0.288, -0.111, 0.303, 2.173, 0.677, 1.026,
    2.173, -0.369, 1.204, 0.030, 1.240, 0.718, 0.158, 0.827, 0.864, 0.926, 0.886, -0.146, 1.400, 0.355, 1.519, 1.370,
    -0.194, 0.891, 1.519, 1.496, -0.535, 0.380, -1.086, 1.078, 0.840, 0.571, -0.262, 0.936, 0.568, 0.554, 0.602,
    1.221, 1.673, -0.263, -0.161, 0.058, -0.535, -0.775, -0.502, -0.614, -0.697, -0.435, -0.465, -0.350, -0.417,
    -0.387, -0.247, -0.369, -0.516, -0.154, -0.559, -0.839, -0.437, -0.475, -0.889, -0.567, -0.455, 0.106, 0.128,
    -0.506, -0.493, 0.448, -0.282, -1.292, -1.569, -1.398, -0.701, -1.328, -0.042, 1.163, -0.151, 0.745, -0.658,
    0.828, 0.747, -0.428, -0.484, -0.134, 0.061, -0.337, 0.435, -0.398, -0.599, 0.177, -0.031, -0.821, -0.019,
    -0.146, 2.091, 0.640, -0.783, 1.667, 0.286, 1.535, 0.869, 0.414, 0.594, -0.324, 2.059, 1.976, 1.795, 2.127,
    1.324, 0.743, -0.201, -0.091, 1.521, 0.646, 0.279, 0.246, 0.288, -1.013, -1.215, -0.796, -0.573, -0.790, -0.762,
    -0.672, -0.660, -0.921, -0.513, 0.504, -0.287, -0.070, -0.159, 0.759, -0.426, 0.276, 1.003, 1.865, 2.032, -0.504,
    -0.573, -0.253, -0.478, -1.237, -1.187, -1.174, -1.201, -0.602, -1.086, -0.541, 0.340, 0.408, 0.633, 1.228,
    0.695, 0.413, 1.018, 0.243, 0.573, 1.063, -0.818, 0.356, 0.210, 0.209, 0.247, -0.152, -0.123, 0.131, 0.652,
    -0.620, 1.693, 0.986, 2.078, 1.314, -0.327, -0.452, 0.147, -0.114, -0.369, -0.886, -0.747, -0.165, -1.092,
    -0.562, 0.116, 0.646, 0.938, -0.423, 0.381, 0.314, -0.759, -0.562, -0.242, 0.672, -0.747, 0.035, -0.917, -0.893,
    -0.573, -0.458, -0.623, -0.538, -0.747, -0.535, -0.804, -0.251, -0.233, 0.104, 0.797, 0.224, -0.979, -0.625,
    -1.201, -0.395, 0.238, 2.018, 0.399, 0.367, -0.068, -0.932, 0.710, 0.700, -0.301, -0.457, -0.090, 0.208, -0.790,
    -0.080, -0.375, 2.279, 1.178, -0.137, -0.312, -0.174, -0.168, 0.062, 0.069, 0.689, 1.740, 1.845, 0.580, -0.282,
    -0.099, -0.103, 0.097, 0.885, 0.693, 0.694, 1.138, 0.430, -0.201, -0.300, 0.249, 0.341, 0.812, -0.660];
  // Kleiber (1932), Table 1: mass (kg) and heat (kcal/day) of the 13 groups
  var KL = [[679, 8274], [342, 6255], [388, 6421], [64.1, 1632], [56.5, 1349], [45.6, 1219.9], [15.5, 525], [11.6, 443],
    [1.96, 106], [0.3, 30.8], [0.226, 25.5], [0.173, 20.2], [0.15, 19.5]];
  var C = KL.reduce(function (s, r) { return s + r[1] * 4184 / 86400 / Math.pow(r[0], 0.75); }, 0) / KL.length;
  // the four animals marked in the still: index in the data, name in en and vi, place of the name, gap (pt)
  var MARKS = [[368, "shrew", "chuột chù", "above", 5], [229, "mouse", "chuột nhắt", "above", 15],
    [159, "person", "người", "above left", 5], [114, "elephant", "voi", "above left", 8]];
  // the named mammals of the readout: index in the data, mass (kg), name in en and vi
  var NAMED = [[229, 0.018, "house mouse", "chuột nhắt"],
    [342, 0.2069, "Norway rat", "chuột cống"], [355, 0.44, "grey squirrel", "sóc xám"],
    [121, 1.2135, "hedgehog", "nhím châu Âu"], [268, 2.1679, "rabbit", "thỏ"], [42, 10.1489, "coyote", "sói đồng cỏ"],
    [274, 50.4, "jaguar", "báo đốm"], [159, 70, "person", "người"], [275, 137.9, "tiger", "hổ"],
    [33, 347, "cattle", "bò nhà"], [114, 3672, "Asian elephant", "voi châu Á"]];
  var MP = 70, PP = 82.78;                               // the person of the data, kg and W
  function lg(x) { return Math.log(x) / Math.LN10; }
  function kleiber(m) { return C * Math.pow(m, 0.75); }
  function slope1(m) { return PP * m / MP; }
  function nearest(m) {
    return NAMED.reduce(function (b, r) { return Math.abs(lg(r[1] / m)) < Math.abs(lg(b[1] / m)) ? r : b; }, NAMED[0]);
  }

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return X0 + (X1 - X0) * (x - XR[0]) / (XR[1] - XR[0]); }
  function Y(y) { return YB - (YB - YT) * (y - YR[0]) / (YR[1] - YR[0]); }
  function P(m, p) { return [X(lg(m)), Y(lg(p))]; }
  function ln(c, p, q, style) {
    return '<line class="' + c + '" x1="' + f(p[0]) + '" y1="' + f(p[1]) + '" x2="' + f(q[0]) + '" y2="' + f(q[1]) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor, style) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function dec(k) { return k === 0 ? "1" : k === 1 ? "10" : "10" + sup(k < 0 ? "−" + -k : String(k)); }
  // does the segment from p to q cross the box b = [x0, y0, x1, y1] (Liang and Barsky)
  function seg(p, q, b) {
    var t0 = 0, t1 = 1, dx = q[0] - p[0], dy = q[1] - p[1];
    var pq = [[-dx, p[0] - b[0]], [dx, b[2] - p[0]], [-dy, p[1] - b[1]], [dy, b[3] - p[1]]];
    for (var i = 0; i < 4; i++) {
      var u = pq[i][0], w = pq[i][1];
      if (u === 0) { if (w < 0) return false; continue; }
      var r = w / u;
      if (u < 0) { if (r > t1) return false; if (r > t0) t0 = r; } else { if (r < t0) return false; if (r < t1) t1 = r; }
    }
    return true;
  }
  function circle(c, p, r, style) {
    return '<circle class="' + c + '" cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="' + r + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  // the mass with two significant digits, in g, kg or t
  function mass(m, t) {
    if (m < 1) return t.num(Math.round(m * 1000), 0) + " g";
    if (m < 1000) return t.num(m, m < 10 ? 1 : 0) + " kg";
    return t.num(m / 1000, 1) + " t";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = Math.pow(10, v.lm), p = kleiber(m), food = 3 * p * 86400 / 15000;
      return { m: m, P: p, pk: p / m, f: 217 * Math.pow(m, -0.27), food: food, share: food / (m * 1000) * 100,
        rel: Math.pow(m / MP, -0.25), say: "rate" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = XR[0]; k <= XR[1]; k++) {
        out.push(ln("grid", [X(k), YB], [X(k), YT]), ln("tick", [X(k), YB], [X(k), YB + 4]));
        out.push(tx("num", X(k), YB + 15, dec(k)));
      }
      for (k = YR[0]; k <= YR[1]; k++) {
        out.push(ln("grid", [X0, Y(k)], [X1, Y(k)]), ln("tick", [X0 - 4, Y(k)], [X0, Y(k)]));
        out.push(tx("num", X0 - 7, Y(k) + 3.5, dec(k), "end"));
      }
      out.push(ln("axis", [X0, YB], [X1, YB]), ln("axis", [X0, YB], [X0, YT]));
      out.push(tx("lab", X1, YB + 31, it("m") + " (kg)", "end"));
      out.push(tx("lab", X0 + 4, YT - 10, it("P") + " (W)", "start"));
      LM.forEach(function (x, j) {
        out.push('<circle class="dot" cx="' + f(X(x)) + '" cy="' + f(Y(LP[j])) + '" r="1.1" style="fill:var(--ink-3,#6b6b6b)"/>');
      });
      out.push(ln("path", P(1.2e-3, kleiber(1.2e-3)), P(9e3, kleiber(9e3)), "stroke-width:1.2"));
      var m0 = 1.0e-2 * MP / PP * 1.1, m1 = 1e4 * MP / PP * 0.9;
      out.push(ln("muted", P(m0, slope1(m0)), P(m1, slope1(m1)), "stroke-dasharray:1.2 2.4;stroke-linecap:round"));
      // the names of the four animals: where the still has them, or else the nearest place clear of the dots and
      // of the two lines and the names before (boxes as 0.56 em a character, 0.75 em above the base line and 0.22 em below)
      var lines = [[P(1.2e-3, kleiber(1.2e-3)), P(9e3, kleiber(9e3))], [P(m0, slope1(m0)), P(m1, slope1(m1))]];
      var placed = [];
      function cuts(b) {
        if (b[0] < X0 + 2) return true;
        if (placed.some(function (c) { return c[2] > b[0] && c[0] < b[2] && c[3] > b[1] && c[1] < b[3]; })) return true;
        for (var j = 0; j < LM.length; j++) {
          var x = X(LM[j]), y = Y(LP[j]), r = MARKS.some(function (q) { return q[0] === j; }) ? 2.4 : 1.1;
          if (x + r > b[0] && x - r < b[2] && y + r > b[1] && y - r < b[3]) return true;
        }
        return lines.some(function (l) { return seg(l[0], l[1], b); });
      }
      MARKS.forEach(function (r) {
        var p = [X(LM[r[0]]), Y(LP[r[0]])], g = r[4] * 1.1, name = en ? r[1] : r[2], w = 6.16 * name.length, best = null;
        out.push(circle("dot-a", p, 2.4));
        var x0 = r[3] === "above" ? p[0] - w / 2 : p[0] - g * 0.7 - w, y0 = r[3] === "above" ? p[1] - g - 2 : p[1] - g * 0.7 - 2;
        for (var d = 0; d <= 12 && !best; d += 2) {
          [[0, 0], [-d, 0], [d, 0], [0, -d], [-d, -d], [d, -d]].forEach(function (o) {
            var b = [x0 + o[0], y0 + o[1] - 8.25, x0 + o[0] + w, y0 + o[1] + 2.42];
            if (!best && !cuts(b)) best = o;
          });
        }
        best = best || [0, 0];
        placed.push([x0 + best[0], y0 + best[1] - 8.25, x0 + best[0] + w, y0 + best[1] + 2.42]);
        out.push(tx("lab", x0 + best[0], y0 + best[1], name, "start"));
      });
      var q = P(2e3, kleiber(2e3));
      out.push(tx("lab a", q[0] + (en ? 5 : -5), q[1] + 15, en ? "slope 3/4" : "độ dốc 3/4", "start"));
      q = P(0.03, slope1(0.03));
      out.push(tx("lab", q[0] + 4, q[1] + 14, en ? "slope 1" : "độ dốc 1", "start", "fill:var(--ink-3,#6b6b6b)"));
      // the mass of the reader: a ring on the line, a smaller ring on the nearest named mammal, and the words at the
      // upper left, where no dot lies
      var a = nearest(m.m);
      out.push(circle("muted", [X(LM[a[0]]), Y(LP[a[0]])], 4, "stroke:var(--ink,#1a1a1a);stroke-width:1"));
      out.push(circle("path", P(m.m, m.P), 5, "stroke-width:1.5"));
      out.push(tx("lab a", X0 + 8, YT + 14, it("m") + " = " + mass(m.m, t), "start"));
      out.push(tx("lab", X0 + 8, YT + 29, (en ? "nearest named mammal: " : "loài có tên gần nhất: ") +
        (en ? a[2] : a[3]) + ", " + mass(a[1], t), "start"));
      return out.join("");
    },
  };
})());
