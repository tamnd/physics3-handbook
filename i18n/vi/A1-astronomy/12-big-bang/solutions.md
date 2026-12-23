---
title: Lời giải
source: content/A1-astronomy/12-big-bang/solutions.md
source_hash: 4b0fc7f4
translator: agent:m1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bbg-ready
1. Khoảng cách gấp ba cho $1/3^2$ thông lượng, $F/9$.
2. $T = b/\lambda_\mathrm{max} = \qty{2.898e-3}{m.K}/\qty{500e-9}{m} = \qty{5800}{K}$.
3. $z = (721.9 - 656.3)/656.3 = 0.100$.
4. Công suất tăng theo $T^4$, gấp 16 lần.
5. $v = H_0 d = \qty{67.4}{km/s/Mpc} \times \qty{100}{Mpc} = \qty{6740}{km/s}$.
:::

::: answer chk:bbg-dark-night
1. Không gian không có tận cùng, các ngôi sao rải đều trong đó, các ngôi sao đã chiếu sáng từ muôn đời, và các ngôi sao tính trung bình đứng yên. Câu trả lời hiện đại bỏ giả thiết thứ ba: vũ trụ có tuổi hữu hạn, nên ánh sáng chỉ đến với ta từ một khoảng cách hữu hạn.
2. B chứa $(1000/100)^2 = 100$ lần nhiều sao hơn. Mỗi ngôi sao trông mờ hơn 100 lần, nên B cho cùng thông lượng như A.
3. $n$ tăng 8 lần, nên $\lambda$ giảm 8 lần và $f = 8 \times 2.6 \times 10^{-15} = 2.1 \times 10^{-14}$.
4. Bụi hấp thụ ánh sáng sao sẽ nóng lên cho đến khi nó phát ra bằng lượng nó nhận vào. Qua thời gian vô tận nó sẽ sáng như các ngôi sao.
:::

::: answer chk:bbg-expansion
1. Mọi khoảng cách giữa các thiên hà ở xa tăng gấp đôi. Ngân Hà giữ nguyên kích thước, vì lực hấp dẫn của chính nó giữ nó lại.
2. $H = 0.01/\qty{1.4e8}{yr} = \qty{7.1e-11}{yr^{-1}}$, hay $1/H = \qty{14e9}{yr}$. Tức là $H = \qty{70}{km/s/Mpc}$, gần với $H_0$.
3. $a = 1/(1 + z) = 1/4$.
4. Không gian đã lớn lên trong khi ánh sáng đi, nên nguồn sáng đã dời ra một khoảng cách lớn hơn quãng đường ánh sáng.
:::

::: answer chk:bbg-hot-past
1. Số photon trong mỗi mét khối giảm $2^3 = 8$ lần, năng lượng của mỗi photon giảm 2 lần, và nhiệt độ giảm 2 lần.
2. Cả hai đều loãng ra khi thể tích tăng. Mỗi photon còn mất năng lượng khi bước sóng của nó bị kéo giãn, trong khi một hạt vật chất giữ nguyên khối lượng.
3. $T = \qty{2.7255}{K} \times 10 = \qty{27.3}{K}$.
4. Có khoảng 1,6 tỉ photon cho mỗi nguyên tử. Photon điển hình có năng lượng quá nhỏ, nhưng số ít photon ở đuôi nóng của đường cong Planck phá vỡ mỗi nguyên tử mới ngay sau khi nó hình thành. Chỉ gần $\qty{3000}{K}$ chúng mới trở nên quá hiếm.
:::

::: answer chk:bbg-cmb
1. Nhiều phổ đi qua cùng một điểm. Một vật đen có hình dạng cố định trên mọi bước sóng, và để cho thấy điều đó cần nhiều điểm, phần lớn ở gần đỉnh, khoảng $\qty{1}{mm}$.
2. $T = \qty{2.7255}{K} \times 1091 = \qty{2974}{K}$, nên $\lambda_\mathrm{max} = \qty{2.898e-3}{m.K}/\qty{2974}{K} = \qty{974}{nm}$, trong vùng hồng ngoại gần.
3. $n_\gamma$ tăng theo $(1 + z)^3 = 1000$, nên bằng $\qty{4.11e5}{cm^{-3}}$.
4. $\Delta T = T_0\, v/c = \qty{2.7255}{K} \times \frac{600}{2.998 \times 10^{5}} = \qty{5.45}{mK}$.
:::

## Bài tập

::: answer exr:bbg-shells
(a) $\qty{4.0e-8}{W/m^2}$. (b) Bằng nhau. (c) Khoảng $3.4 \times 10^{10}$ lớp vỏ. (d) $\qty{2.0e16}{ly}$, gấp $2 \times 10^{11}$ lần kích thước Ngân Hà.
:::

::: solution exr:bbg-shells
(a) $n = \qty{0.1}{pc^{-3}} = 0.1/(\qty{3.086e16}{m})^3 = \qty{3.40e-51}{m^{-3}}$ và $\Delta r = \qty{3.086e16}{m}$. Vậy $F = n L \Delta r = \qty{3.40e-51}{m^{-3}} \times \qty{3.83e26}{W} \times \qty{3.086e16}{m} = \qty{4.0e-8}{W/m^2}$. (b) Bằng nhau: theo @eq:bbg-shell-flux thông lượng của một lớp vỏ không phụ thuộc vào bán kính của nó. (c) $\qty{1361}{W/m^2} / \qty{4.0e-8}{W/m^2} = 3.4 \times 10^{10}$ lớp vỏ, ra đến $3.4 \times 10^{10}$ parsec. (d) $\sigma = \pi (\qty{6.96e8}{m})^2 = \qty{1.52e18}{m^2}$, nên $\lambda = 1/(n\sigma) = \qty{1.93e32}{m} = \qty{2.0e16}{ly}$. Con số đó gấp $2 \times 10^{11}$ lần kích thước thiên hà. Các ngôi sao của Ngân Hà chỉ phủ một phần rất nhỏ bầu trời của ta, và theo phần lớn các hướng ta nhìn ra ngoài đĩa.
:::

::: answer exr:bbg-fuel
(a) $\qty{0.84}{J/m^3}$. (b) $\qty{3.7e-29}{kg/m^3}$, hay $\qty{3.3e-12}{J/m^3}$. (c) Không, thiếu khoảng $2.5 \times 10^{11}$ lần. (d) Các ngôi sao chứa quá ít năng lượng để lấp đầy bầu trời bằng ánh sáng.
:::

::: solution exr:bbg-fuel
(a) $4\sigma T^4/c = 4 \times \qty{5.67e-8}{W/(m^2 K^4)} \times (\qty{5772}{K})^4 / \qty{3.00e8}{m/s} = \qty{0.84}{J/m^3}$. (b) Hình lập phương có cạnh $4000 \times \qty{9.461e15}{m} = \qty{3.78e19}{m}$ và thể tích $\qty{5.42e58}{m^3}$. Vậy $\rho = \qty{1.99e30}{kg}/\qty{5.42e58}{m^3} = \qty{3.7e-29}{kg/m^3}$, và $\rho c^2 = \qty{3.3e-12}{J/m^3}$. (c) $\qty{0.84}{J/m^3} / \qty{3.3e-12}{J/m^3} = 2.5 \times 10^{11}$. Ngay cả nếu toàn bộ khối lượng của chúng biến thành ánh sáng, các ngôi sao vẫn thiếu chừng ấy lần. (d) Các ngôi sao không thể chiếu sáng đủ lâu để lấp đầy bầu trời. Một vũ trụ có các ngôi sao với kho năng lượng hữu hạn không thể đã chiếu sáng từ muôn đời, nên nghịch lí Olbers mất hết sức nặng.
:::

::: answer exr:bbg-grid-speeds
(a) $\qty{0.1}{Mpc}$ và $\qty{0.3}{Mpc}$. (b) 674, 1348 và $\qty{2022}{km/s}$. (c) $\qty{1348}{km/s}$, $\qty{674}{km/s}$ và $\qty{674}{km/s}$. (d) $\qty{67.4}{km/s/Mpc}$ cho cả hai.
:::

::: solution exr:bbg-grid-speeds
(a) Mọi khoảng cách tăng 1 phần trăm: $\qty{0.1}{Mpc}$ từ A đến B và $\qty{0.3}{Mpc}$ từ A đến D. (b) Trong $1.45 \times 10^{8}$ năm, tức $\qty{4.58e15}{s}$, quãng $\qty{0.1}{Mpc} = \qty{3.086e21}{m}$ cho $v = \qty{674}{km/s}$ với B. C ở khoảng cách gấp đôi lùi xa với $\qty{1348}{km/s}$, và D với $\qty{2022}{km/s}$. (c) Từ C, A và B ở cách 20 và $\qty{10}{Mpc}$, còn D ở cách $\qty{10}{Mpc}$ về phía bên kia. Tốc độ của chúng là $\qty{1348}{km/s}$, $\qty{674}{km/s}$ và $\qty{674}{km/s}$, đều rời xa C. (d) Cả hai tìm được $v/d = \qty{674}{km/s}/\qty{10}{Mpc} = \qty{67.4}{km/s/Mpc}$, bằng $H_0$. Không thiên hà nào đặc biệt.
:::

::: answer exr:bbg-lyman
(a) $z = 12.0$. (b) $a = 0.077$. (c) $\qty{77}{kpc}$. (d) Ở $\qty{8.53}{\micro m}$, trong vùng hồng ngoại.
:::

::: solution exr:bbg-lyman
(a) $1 + z = 1580/121.6 = 12.99$, nên $z = 12.0$. (b) $a = 1/(1 + z) = 0.077$. (c) Theo @eq:bbg-scale, $\qty{1}{Mpc} \times 0.077 = \qty{77}{kpc}$, cỡ kích thước một thiên hà lớn ngày nay. (d) Mọi bước sóng tăng cùng một hệ số: $\qty{656.3}{nm} \times 12.99 = \qty{8530}{nm} = \qty{8.53}{\micro m}$, trong vùng hồng ngoại giữa.
:::

::: answer exr:bbg-faster
(a) $1.38\,c$. (b) Không gian giữa ta và nó lớn lên; không gì vượt qua vật nào nhanh hơn ánh sáng. (c) Không gian ở giữa lớn lên nhanh hơn quãng mà ánh sáng đi được. (d) Ở tuổi 2,5 tỉ năm, với $a = 0.28$.
:::

::: solution exr:bbg-faster
(a) $v/c = H_0 d/c = d/(c/H_0) = \qty{20e9}{ly}/\qty{14.5e9}{ly} = 1.38$. (b) Thuyết tương đối cấm một vật vượt qua một vật khác ở gần nhanh hơn ánh sáng. Ở đây không vật nào chuyển động nhanh qua không gian quanh nó. Không gian giữa ta và thiên hà lớn lên, và trên một khoảng cách lớn sự lớn lên đó có thể cộng lại thành hơn $c$. (c) Ánh sáng đi về phía ta với tốc độ $c$ qua không gian quanh nó. Không gian đó lùi xa ta với $1.38\,c$, nên lúc đầu ánh sáng bị lùi lại. (d) Vũ trụ khi đó $\qty{13.8e9}{yr} - \qty{11.3e9}{yr} = \qty{2.5e9}{yr}$ tuổi, và $a = 1/(1 + z) = 1/3.6 = 0.28$. Khi đó thiên hà ở gần hơn nhiều, và ánh sáng rời nó có thể tiến lên được.
:::

::: answer exr:bbg-box-energy
(a) $\qty{2.73}{K}$. (b) $\qty{0.0612}{J/m^3}$ và $\qty{4.18e-14}{J/m^3}$, tỉ số $1.46 \times 10^{12}$. (c) $1.33 \times 10^{9}$, nên mỗi photon mất 1100 lần năng lượng.
:::

::: solution exr:bbg-box-energy
(a) $T = \qty{3000}{K}/1100 = \qty{2.73}{K}$, theo @eq:bbg-temperature. (b) Lúc đầu, $4 \times \qty{5.67e-8}{W/(m^2 K^4)} \times (\qty{3000}{K})^4 / \qty{3.00e8}{m/s} = \qty{0.0612}{J/m^3}$. Lúc cuối, $\qty{4.18e-14}{J/m^3}$. Tỉ số là $1100^4 = 1.46 \times 10^{12}$. (c) Thể tích tăng $1100^3 = 1.33 \times 10^{9}$ lần, nên số photon trong mỗi mét khối giảm chừng ấy lần. Năng lượng mỗi mét khối giảm $1100^4$ lần, nên năng lượng của mỗi photon giảm $1100^4/1100^3 = 1100$ lần, khi bước sóng của nó bị kéo giãn.
:::

::: answer exr:bbg-equality
(a) $a = 1/3500$, $z = 3500$. (b) $z = 35\,000$. (c) Khoảng $\qty{95000}{K}$.
:::

::: solution exr:bbg-equality
(a) Tỉ số $\rho_\mathrm{r}/\rho_\mathrm{m} = (1/3500)/a$ bằng 1 khi $a = 1/3500 = 2.9 \times 10^{-4}$, ở $z = 1/a - 1 = 3500$. Bài đọc cho 3400 từ những giá trị chính xác hơn. (b) Tỉ số bằng 10 khi $a = 1/35\,000$, ở $z \approx 35\,000$. (c) $T = \qty{2.7255}{K} \times 35\,000 = \qty{95000}{K}$. Khi đó hiđrô bị ion hóa hoàn toàn.
:::

::: answer exr:bbg-penzias
(a) 0,072, nhỏ. (b) $1.2 \times 10^{-6}$. (c) Tín hiệu trên mỗi đơn vị bước sóng chỉ bằng một phần triệu giá trị đỉnh, nhưng ăng-ten rất ít nhiễu và không khí trong suốt ở 7 cm.
:::

::: solution exr:bbg-penzias
(a) $hc/(\lambda k_\mathrm{B} T) = \qty{1.4388e-2}{m K}/(\qty{0.0735}{m} \times \qty{2.7255}{K}) = 0.072$. Nó nhỏ, nên sóng vô tuyến nằm xa ngoài đuôi dài của đường cong Planck. (b) Với $x = hc/(\lambda k_\mathrm{B} T)$, $B_\lambda \propto 1/(\lambda^5 (e^x - 1))$. Ở đỉnh, $x = 4.97$. Tỉ số là $(1.063/73.5)^5 \times (e^{4.97} - 1)/(e^{0.072} - 1) = 6.3 \times 10^{-10} \times 143/0.0745 = 1.2 \times 10^{-6}$. (c) Ở đuôi phổ công suất rất nhỏ, và chỉ một máy thu được làm để nghe những vệ tinh yếu mới bắt được nó. Nhưng ở 7 cm không khí để sóng vô tuyến đi qua, và mặt đất ấm gây ít nhiễu ở đó, nên phần dư nhỏ có thể đo được từ mặt đất.
:::

::: answer exr:bbg-cmb-energy
(a) $\qty{4.17e-14}{J/m^3}$. (b) $\qty{4.6e-31}{kg/m^3}$. (c) Khoảng 5800 lần. (d) Các neutrino.
:::

::: solution exr:bbg-cmb-energy
(a) $4 \times \qty{5.670e-8}{W/(m^2 K^4)} \times (\qty{2.7255}{K})^4 / \qty{2.998e8}{m/s} = \qty{4.17e-14}{J/m^3}$. (b) $\qty{4.17e-14}{J/m^3} / (\qty{2.998e8}{m/s})^2 = \qty{4.6e-31}{kg/m^3}$. (c) $\qty{2.69e-27}{kg/m^3}/\qty{4.6e-31}{kg/m^3} = 5800$. (d) Các photon không phải là toàn bộ bức xạ. Vũ trụ sơ khai còn để lại một phông neutrino, chúng chuyển động với tốc độ gần bằng tốc độ ánh sáng và được tính là bức xạ. Chúng cộng thêm khoảng hai phần ba vào phần của photon, và tổng cộng vào khoảng 1/3500 vật chất.
:::

::: answer exr:bbg-dipole-year
(a) $\qty{0.27}{mK}$. (b) Nó lớn lên và nhỏ đi tối đa $\qty{0.27}{mK}$ trong một năm, và hướng của nó dao động một chút. (c) Tốc độ của Trái Đất đã biết, nên tín hiệu nó tạo ra được biết trước.
:::

::: solution exr:bbg-dipole-year
(a) $\Delta T = T_0\, v/c = \qty{2.7255}{K} \times \frac{29.8}{2.998 \times 10^{5}} = \qty{2.7e-4}{K} = \qty{0.27}{mK}$. (b) Vận tốc của Trái Đất cộng vào vận tốc của Mặt Trời, $\qty{370}{km/s}$. Khi Trái Đất chuyển động cùng chiều với Mặt Trời, lưỡng cực lớn lên. Nửa năm sau Trái Đất chuyển động theo chiều ngược lại, và lưỡng cực nhỏ đi. Sự thay đổi tối đa là $\qty{0.27}{mK}$, ít hơn khi quỹ đạo nghiêng so với hướng của lưỡng cực. (c) Độ lớn và thời điểm của sự thay đổi suy ra từ quỹ đạo của Trái Đất, vốn được biết rất chính xác. Nếu thiết bị tìm thấy chúng, thang nhiệt độ của nó là đúng.
:::
