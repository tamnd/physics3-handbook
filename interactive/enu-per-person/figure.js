/* B2, chapter 1, fig:enu-per-person. The primary power per person of figs/B2/b2-01-per-person.py: the total energy
   supply per person of data/B2/owid-energy (physical energy content, extract/per-person.csv, column
   energy_per_person_kwh), in kW h per person and year for 1965 to 2025, times 1000/8760 to give watts, on a
   logarithmic axis. The reader sets the last year drawn; each line ends at that year with its name. Names that would
   touch are pushed apart, at least 11 px, and a short line joins each name to its dot. The dashed line is the power
   of 2000 kcal of food a day, 96.9 W. At the start, 2025, the lines are those of the still picture. */
phbFigure("enu-per-person", (function () {
  var KWH = {
    us: [
      71812.4, 74931.9, 76410.7, 80174.6, 83231.3, 85255.0, 85852.1, 89211.4, 92202.8, 88816.6, 85689.4, 89851.5,
      91948.5, 92610.3, 92727.3, 88253.5, 84888.6, 80104.2, 78862.5, 82367.5, 81782.6, 81768.0, 84188.6, 87551.1,
      88626.9, 87859.4, 86760.1, 87274.5, 87907.0, 88713.9, 89328.8, 91245.4, 90979.4, 90968.0, 91794.8, 93272.0,
      90610.8, 90823.2, 90189.2, 91201.6, 90348.9, 88619.5, 89215.8, 86038.2, 80790.1, 82758.3, 80796.2, 78021.1,
      79363.7, 79442.9, 77959.3, 76891.1, 76127.7, 78242.5, 76923.0, 70529.6, 74114.0, 75007.1, 73724.6, 74018.4,
      75051.3],
    uk: [
      42497.4, 42477.6, 42259.2, 43612.6, 45044.1, 45760.1, 44776.2, 45288.8, 47428.8, 45028.3, 42450.8, 43334.6,
      44199.2, 44439.3, 46479.2, 42296.3, 41095.5, 40587.3, 40743.4, 40653.5, 42305.5, 43330.9, 43163.4, 43635.1,
      43600.6, 43769.1, 44580.0, 44169.8, 44639.9, 43961.5, 44013.0, 46084.4, 45146.3, 45348.5, 44951.7, 45177.8,
      45546.6, 44315.2, 44818.9, 44837.9, 44881.7, 43949.2, 42312.1, 41152.7, 38600.1, 39123.2, 36406.0, 36828.2,
      36600.4, 34024.0, 33927.5, 33180.5, 32674.9, 32206.3, 30987.2, 27432.8, 27696.6, 27354.9, 25932.9, 25610.9,
      25128.8],
    cn: [
      2063.8, 2189.2, 1922.6, 1884.7, 2243.6, 2811.4, 3250.0, 3420.7, 3529.2, 3560.1, 3924.3, 4071.9, 4382.3, 4755.9,
      4825.0, 4794.3, 4646.2, 4766.5, 4983.7, 5283.6, 5632.7, 5810.3, 6161.6, 6503.9, 6706.1, 6666.7, 6913.3, 7191.2,
      7651.4, 8043.0, 8180.5, 8564.7, 8540.8, 8485.2, 8731.9, 8953.7, 9333.6, 10127.2, 11810.4, 13712.6, 15494.8,
      16883.5, 18231.4, 18642.0, 19387.0, 20499.8, 22054.2, 22599.0, 23236.2, 23499.2, 23558.8, 23412.1, 24108.8,
      25079.9, 25765.1, 26382.6, 27799.7, 28280.0, 30086.7, 31075.8, 31815.4],
    world: [
      12470.2, 12878.1, 13091.7, 13598.4, 14240.7, 14864.8, 15142.2, 15670.7, 16288.4, 16012.0, 15832.4, 16424.1,
      16727.0, 17055.2, 17302.3, 16830.0, 16443.2, 16050.3, 16019.5, 16460.3, 16614.9, 16691.2, 17002.7, 17328.1,
      17381.5, 17270.4, 17106.3, 16943.7, 16781.6, 16754.1, 16839.1, 17092.8, 17013.0, 16877.8, 16944.7, 17172.1,
      17155.5, 17314.2, 17715.1, 18357.7, 18728.2, 19032.5, 19378.9, 19310.5, 18740.5, 19403.4, 19590.1, 19578.1,
      19627.1, 19563.2, 19476.6, 19434.1, 19583.4, 19873.2, 19794.5, 18763.2, 19556.2, 19689.7, 19881.6, 20153.7,
      20257.7],
    vn: [
      775.4, 1333.8, 1802.3, 1827.8, 2115.1, 2157.2, 1875.7, 1784.7, 1843.2, 1335.9, 1449.4, 806.9, 840.6, 842.6,
      882.9, 976.1, 955.1, 998.3, 1033.2, 1005.2, 994.9, 1061.8, 1177.9, 1141.1, 1000.4, 1017.0, 988.9, 1049.6,
      1183.9, 1289.4, 1477.4, 1671.4, 1954.9, 2123.5, 2111.7, 2406.5, 2651.8, 2917.7, 3133.6, 4041.6, 4181.0, 3683.0,
      3937.4, 4815.8, 4788.0, 5597.2, 5919.4, 5858.2, 6072.1, 6685.5, 7391.6, 7932.8, 8107.3, 9469.4, 10763.4,
      10760.1, 10092.3, 10616.7, 11659.9, 12462.6, 12847.3],
    ind: [
      1187.3, 1196.7, 1201.3, 1250.0, 1356.9, 1290.5, 1306.7, 1354.3, 1347.4, 1405.9, 1463.7, 1499.9, 1545.1, 1542.5,
      1605.3, 1615.7, 1753.8, 1719.9, 1778.8, 1850.2, 1920.3, 2015.6, 2111.5, 2244.0, 2387.8, 2511.0, 2583.7, 2676.4,
      2688.2, 2763.2, 2931.3, 3007.4, 3117.1, 3225.5, 3260.1, 3378.7, 3340.7, 3406.8, 3470.7, 3660.7, 3827.9, 3951.1,
      4222.7, 4425.3, 4710.3, 4846.4, 5012.3, 5236.1, 5316.0, 5609.4, 5732.7, 5929.3, 6057.8, 6320.4, 6374.3, 5952.1,
      6421.5, 6685.4, 7156.9, 7431.8, 7419.3],
  };
  var ORDER = ["us", "uk", "cn", "world", "vn", "ind"];
  var CLS = { us: "alt", uk: "alt", cn: "alt", world: "line", vn: "path", ind: "alt" };
  var NAME = {
    en: { us: "United States", uk: "United Kingdom", cn: "China", world: "World", vn: "Vietnam", ind: "India" },
    vi: { us: "Hoa Kỳ", uk: "Vương quốc Anh", cn: "Trung Quốc", world: "Thế giới", vn: "Việt Nam", ind: "Ấn Độ" },
  };
  var FOOD = 2000 * 4184 / 86400, W = 360, H = 226, X0 = 48, X1 = 254, YB = 206, YT = 20;
  var LO = Math.log(50) / Math.LN10, HI = Math.log(20000) / Math.LN10;
  function PX(y) { return X0 + (X1 - X0) * (y - 1965) / 60; }
  function PY(w) { return YB - (YB - YT) * (Math.log(w) / Math.LN10 - LO) / (HI - LO); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function watts(key, year) { return KWH[key][year - 1965] * 1000 / 8760; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = { year: v.year }, k;
      for (k = 0; k < ORDER.length; k++) m[ORDER[k]] = watts(ORDER[k], v.year);
      m.vnr = Math.round(m.vn);
      m.times = Math.round(m.vn / FOOD);
      m.say = m.vn >= 2 * FOOD ? "times" : "near";
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y;
      var L = t.lang === "vi" ? "vi" : "en", ticks = [100, 300, 1000, 3000, 10000];
      for (k = 0; k < ticks.length; k++) {
        var s = t.num(ticks[k], 0);
        if (ticks[k] >= 10000) s = s.slice(0, -3) + "\u2009" + s.slice(-3);
        out.push(ln("grid", X0, PY(ticks[k]), X1, PY(ticks[k])), ln("tick", X0 - 3, PY(ticks[k]), X0, PY(ticks[k])));
        out.push(tx("num", X0 - 6, PY(ticks[k]) + 3.5, s, "end"));
      }
      for (y = 1965; y <= 2025; y += 10) {
        out.push(ln("tick", PX(y), YB, PX(y), YB + 3), tx("num", PX(y), YB + 14, t.num(y, 0)));
      }
      out.push(ln("ref", X0, PY(FOOD), X1, PY(FOOD)));
      out.push(tx("num", X1 + 4, PY(FOOD) + 3.5, L === "vi" ? "thức ăn" : "food", "start"));
      var ends = [];
      for (k = 0; k < ORDER.length; k++) {
        var key = ORDER[k], pts = [];
        for (y = 1965; y <= v.year; y++) pts.push(f(PX(y)) + "," + f(PY(watts(key, y))));
        if (pts.length > 1) out.push('<polyline class="' + CLS[key] + '" points="' + pts.join(" ") + '"/>');
        out.push('<circle class="' + (key === "vn" ? "dot-a" : "dot") + '" cx="' + f(PX(v.year)) + '" cy="' +
          f(PY(m[key])) + '" r="2.2"/>');
        ends.push({ key: key, dot: PY(m[key]), y: PY(m[key]) + 3.5 });
      }
      ends.sort(function (a, b) { return a.y - b.y; });
      for (k = 1; k < ends.length; k++) if (ends[k].y < ends[k - 1].y + 11) ends[k].y = ends[k - 1].y + 11;
      for (k = ends.length - 1; k >= 0; k--) {
        var lim = k === ends.length - 1 ? YB : ends[k + 1].y - 11;
        if (ends[k].y > lim) ends[k].y = lim;
      }
      for (k = 0; k < ends.length; k++) {
        out.push(ln("tick", PX(v.year) + 3, ends[k].dot, PX(v.year) + 9, ends[k].y - 3.5));
        out.push(tx(ends[k].key === "vn" ? "lab a" : "lab", PX(v.year) + 11, ends[k].y, NAME[L][ends[k].key], "start"));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 6));
      out.push(tx("lab", X0 + 4, YT - 8, '<tspan class="it">p</tspan> (W)', "start"));
      return out.join("");
    },
  };
})());
