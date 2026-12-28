---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/11-green/solutions.md
source_hash: "ff917444"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:grn-ready
1. Hàm delta chọn ra $x = 2$, nên tích phân thứ nhất bằng $2^2 + 1 = 5$. Điểm $x = 2$ nằm ngoài khoảng $0 < x < 1$, nên tích phân thứ hai bằng $0$.
2. Ngay sau cú hích $x = 0$ và $\dot{x} = \qty{0.10}{N s}/\qty{0.50}{kg} = \qty{0.20}{m/s}$. Sau đó $x = (0{,}20/20)\sin 20t = 0{,}010\sin 20t$ mét, với biên độ lớn nhất \qty{1.0}{cm}.
3. $\partial^2(1/r)/\partial x^2 = (3x^2 - r^2)/r^5$, và ba số hạng như thế cộng lại bằng $(3r^2 - 3r^2)/r^5 = 0$. Tại $r = 0$ toán tử Laplace cho $-4\pi\,\delta^3(\mathbf{r})$: một điểm có trọng số $-4\pi$.
4. Khi $u_{tt} = 0$ phương trình trở thành $u'' = 0$, có nghiệm là các đường thẳng $u = a + bx$.
5. $(1\cdot u')' - m^2u = 0$ là @eq:stl-form với $p = 1$, $q = m^2$ và không có số hạng chứa $\lambda$. $(\sinh mx)'' = m^2\sinh mx$, và $\bigl(\sinh m(L - x)\bigr)'' = m^2\sinh m(L - x)$, vì hai dấu trừ của quy tắc đạo hàm hàm hợp triệt tiêu nhau.
:::

::: answer chk:grn-string
1. $F = \qty{0.981}{N}$, nên điểm giữa hạ xuống $FL/(4F_\mathrm{T}) = 0{,}981\times 1{,}20/24$ mét, tức \qty{49.1}{mm}. Độ dốc là $\qty{49.1}{mm}/\qty{0.60}{m} = 0{,}082$, vẫn nhỏ.
2. Giữa hai túi sợi dây không mang tải nào. Một đoạn không mang tải chỉ chịu hai lực kéo của dây ở hai đầu, và hai lực ấy chỉ cân bằng khi chúng nằm trên cùng một đường thẳng.
3. Độ võng là $wL^2/(8F_\mathrm{T})$, nên $w = 8F_\mathrm{T}d/L^2 = 8\times 6{,}0\times 0{,}0050/1{,}44 = \qty{0.167}{N/m}$, bằng trọng lượng của \qty{17}{g} trên mỗi mét.
:::

::: answer chk:grn-construction
1. $C = 1\cdot(L - x) - x\cdot(-1) = L$, tại $x = 0$, tại $x = L$ và ở mọi chỗ giữa hai đầu. Vậy $G = x_<(L - x_>)/L$, chính hình lều của @eq:grn-string.
2. $p = kA$ có đơn vị \unit{W m/K}, $q = hP$ có đơn vị \unit{W/(m K)}, và $G$ có đơn vị \unit{K/W}, tức độ tăng nhiệt độ ứng với mỗi oát nhiệt.
3. Theo tính thuận nghịch, nó vẫn là \qty{8.37}{K}.
:::

::: answer chk:grn-causal
1. Trước $t'$ lực bằng không và vật đứng yên, mà chuyển động tự do duy nhất bắt đầu từ trạng thái đứng yên là không chuyển động gì cả. Điều kiện cần là dao động tử đứng yên lúc ban đầu.
2. Dao động tử ở mọi thời điểm đều như nhau, nên dời cú hích đi bao nhiêu theo thời gian thì dao động cũng dời đi bấy nhiêu. Sợi dây thì có hai cái cột ở những chỗ cố định, nên dời túi đi là làm hình lều thay đổi.
3. Gấp đôi độ lún cuối cùng, $2\times\qty{500}{N}/\qty{2.0e4}{N/m} = \qty{5.0}{cm}$.
:::

::: answer chk:grn-poisson
1. Phía trên tấm, thế phải là nghiệm của $-\nabla^2\phi = \rho/\varepsilon_0$ chỉ với điện tích thật. Thêm một điện tích vào đó là đổi sang một bài toán khác.
2. Trong bán kính $\sqrt{3}\times\qty{1.0}{cm} = \qty{1.7}{cm}$.
3. Lực tỉ lệ với $1/z_0^2$, nên nó giảm còn một phần tư, \qty{1.2e-9}{N}. Công tỉ lệ với $1/z_0$, nên nó giảm một nửa, còn \qty{9.8e-15}{J}.
:::

::: answer chk:grn-heat-wave
1. Theo @eq:grn-heat-peak, phải chờ lâu gấp bốn lần so với cảm biến ở \qty{6}{cm} và chỉ nóng thêm một nửa: \qty{61.9}{s} và \qty{0.47}{K}. Tới lúc ấy bề mặt đã lấy đi khoảng một phần sáu lượng nhiệt, nên đỉnh thật thấp hơn.
2. Trên sợi dây, cú búng đẩy mọi điểm nằm giữa hai mép lệch đi cùng một khoảng, và vì không còn lực nào kéo về, mỗi điểm cứ ở yên đó. Trong không gian, âm thanh trải ra trên một mặt cầu, và phía sau mặt cầu không còn gì: đó là một tính chất của không gian ba chiều.
3. $\qty{343}{m/s}\times\qty{3.0}{s} = \qty{1.0}{km}$. Ánh sáng chỉ mất vài micrô giây.
:::

::: answer chk:grn-modes
1. Các mode chẵn $\sin(n\pi x/L)$ với $n = 2, 4, 6$ bằng không ở giữa dây, nên số hạng của chúng trong @eq:grn-modes có thừa số $\sin(n\pi/2) = 0$.
2. Những mode có $\sin(n\pi/4) = 0$, tức là các mode $4$, $8$, $12$, v.v.
3. $kL/2 = (\pi/2)(12{,}0/13{,}18) = 1{,}431$, nên biên độ là $\qty{5.0}{mm}\times\tan(1{,}431)/1{,}431 = \qty{24.8}{mm}$.
:::

::: answer chk:grn-cord-lab
1. $F_\mathrm{T} = \qty{0.4905}{N}\times\qty{1.00}{m}/(4\times\qty{0.020}{m}) = \qty{6.1}{N}$.
2. Sợi dây đã võng sẵn dưới trọng lượng riêng, và hai cột có thể không cao bằng nhau. Theo nguyên lí chồng chất, túi cộng cái lều của nó vào hình dạng ấy, nên độ võng do túi là phần thay đổi so với tấm ảnh chụp khi chưa treo túi.
3. Với dây thép, lực căng tăng theo tải, nên hai túi kéo dây căng hơn một túi, và độ võng của hai túi không cộng được với nhau.
:::

## Phần mở đầu

::: answer exr:grn-predict-check
(a) \qty{12.3}{mm}. (b) \qty{12.3}{mm}. (c) \qty{18.4}{mm} khi túi ở A, \qty{24.5}{mm} khi túi ở B. (d) Tính thuận nghịch, @eq:grn-reciprocity.
:::

::: solution exr:grn-predict-check
Trọng lượng là $F = \qty{0.4905}{N}$, và $F/F_\mathrm{T} = 0{,}08175$. (a) B ở \qty{60}{cm} nằm bên phải A, nên $G = x'(L - x)/L = 0{,}30\times 0{,}60/1{,}20 = \qty{0.15}{m}$, và độ võng là $0{,}08175\times\qty{0.15}{m} = \qty{12.3}{mm}$. (b) Bây giờ A nằm bên trái túi, nên lại có $G = x(L - x')/L = 0{,}30\times 0{,}60/1{,}20 = \qty{0.15}{m}$, và độ võng là \qty{12.3}{mm}. (c) Dưới túi ở A, $G = 0{,}30\times 0{,}90/1{,}20 = \qty{0.225}{m}$, nên độ võng là \qty{18.4}{mm}. Dưới túi ở B, $G = 0{,}60\times 0{,}60/1{,}20 = \qty{0.30}{m}$, nên độ võng là \qty{24.5}{mm}. (d) Hình lều khi túi ở A và hình lều khi túi ở B có dạng khác nhau. Nhưng $G(x, x')$ không đổi khi đổi chỗ $x$ và $x'$, vì $x_<$ và $x_>$ vẫn giữ nguyên: đó là tính thuận nghịch, @eq:grn-reciprocity.
:::

## Tải điểm

::: answer exr:grn-two-bags
(a) \qty{30.7}{mm} dưới túi ở \qty{30}{cm}, \qty{36.8}{mm} ở chính giữa, \qty{42.9}{mm} dưới túi ở \qty{90}{cm}. (b) $0{,}102$, $0{,}020$ và $-0{,}143$. (c) $\qty{0.613}{N} + \qty{0.858}{N} = \qty{1.472}{N}$, đúng bằng hai trọng lượng. (d) Có, chính xác tới khoảng một phần trăm.
:::

::: solution exr:grn-two-bags
(a) Hai trọng lượng là \qty{0.4905}{N} và \qty{0.981}{N}. Ở \qty{30}{cm}: túi thứ nhất cho $0{,}4905\times 0{,}225/6{,}0 = \qty{18.4}{mm}$, còn túi thứ hai, với $G(0{,}30; 0{,}90) = 0{,}30\times 0{,}30/1{,}20 = \qty{0.075}{m}$, cho $0{,}981\times 0{,}075/6{,}0 = \qty{12.3}{mm}$; cộng lại \qty{30.7}{mm}. Ở chính giữa: $0{,}4905\times 0{,}15/6{,}0 + 0{,}981\times 0{,}15/6{,}0 = \qty{36.8}{mm}$. Ở \qty{90}{cm}: $0{,}4905\times 0{,}075/6{,}0 + 0{,}981\times 0{,}225/6{,}0 = \qty{42.9}{mm}$. (b) Các đoạn đều thẳng, nên độ dốc của chúng là $30{,}7/300 = 0{,}102$, $(42{,}9 - 30{,}7)/600 = 0{,}020$ và $-42{,}9/300 = -0{,}143$. (c) Ở cái cột bên trái sợi dây kéo lên với lực $6{,}0\times 0{,}102 = \qty{0.613}{N}$, ở cái cột bên phải với lực $6{,}0\times 0{,}143 = \qty{0.858}{N}$. Tổng của chúng là $0{,}150\times 9{,}81 = \qty{1.472}{N}$. (d) Mô hình dùng độ dốc thay cho sin của góc nghiêng. Với độ dốc $0{,}143$, hai đại lượng này lệch nhau khoảng $0{,}143^2/2$, tức một phần trăm.
:::

::: answer exr:grn-slackline
(a) Khoảng \qty{2.6}{kN}. (b) $0{,}13$; mô hình chấp nhận được, chính xác tới khoảng một phần trăm. (c) Cách một trong hai thân cây \qty{2.2}{m}.
:::

::: solution exr:grn-slackline
(a) Ở chính giữa $d = FL/(4F_\mathrm{T})$, nên $F_\mathrm{T} = FL/(4d) = \qty{687}{N}\times\qty{15}{m}/(4\times\qty{1.0}{m}) = \qty{2.6}{kN}$. (b) Mỗi nửa dây hạ xuống \qty{1.0}{m} trên chiều dài \qty{7.5}{m}, tức độ dốc $0{,}13$. Sin của góc và độ dốc lệch nhau chưa tới một phần trăm, nên mô hình chấp nhận được. (c) Độ võng dưới chân người là $(F/F_\mathrm{T})\,x'(L - x')/L$. Cho nó bằng \qty{0.50}{m} ta được $x'(L - x')/L = \qty{1.875}{m}$, tức $x'^2 - 15x' + 28{,}1 = 0$ tính bằng mét, và $x' = \qty{2.2}{m}$.
:::

::: answer exr:grn-washing-line
(a) $u = \bigl[F\,G(x; 1{,}5) + w\int_{3{,}0}^{5{,}0}G(x, x')\,\mathrm{d}x'\bigr]/F_\mathrm{T}$, với $F = \qty{11.8}{N}$ và $w = \qty{9.81}{N/m}$. (b) \qty{9.2}{cm} và \qty{10.9}{cm}. (c) Thẳng từ \qty{0}{m} đến \qty{1.5}{m}, từ \qty{1.5}{m} đến \qty{3.0}{m} và từ \qty{5.0}{m} đến \qty{6.0}{m}; cong ở dưới tấm ga. (d) Ở \qty{3.37}{m}, thấp xuống \qty{11.6}{cm}.
:::

::: solution exr:grn-washing-line
(a) Chiếc khăn là một tải điểm $F = 1{,}2\times 9{,}81 = \qty{11.77}{N}$, còn tấm ga là một tải $w = 2{,}0\times 9{,}81/2{,}0 = \qty{9.81}{N/m}$ trải từ \qty{3.0}{m} đến \qty{5.0}{m}. (b) Dưới chiếc khăn, hình lều của chính nó cho $11{,}77\times(1{,}5\times 4{,}5/6{,}0)/250 = \qty{5.30}{cm}$. Tấm ga nằm bên phải, nơi $G = x(L - x')/L$, nên nó cho $(9{,}81/250)\times 1{,}5\times\int_{3}^{5}(6 - x')\,\mathrm{d}x'/6 = 0{,}0392\times 1{,}5\times 4/6 = \qty{3.92}{cm}$; cộng lại \qty{9.22}{cm}. Ở \qty{4.0}{m} chiếc khăn cho $11{,}77\times(1{,}5\times 2{,}0/6{,}0)/250 = \qty{2.35}{cm}$. Tấm ga cho $(9{,}81/250)\bigl[(2/6)\int_3^4 x'\,\mathrm{d}x' + (4/6)\int_4^5(6 - x')\,\mathrm{d}x'\bigr] = 0{,}0392\times(1{,}167 + 1{,}0) = \qty{8.50}{cm}$; cộng lại \qty{10.86}{cm}. (c) Ở chỗ không có tải, $u'' = 0$. Dưới tấm ga $u'' = -w/F_\mathrm{T} = \qty{-0.0392}{m^{-1}}$, một đường parabol. (d) Ở \qty{3.0}{m} độ võng là \qty{11.38}{cm}, và đoạn thẳng đi từ chiếc khăn tới vẫn còn đi xuống $(11{,}38 - 9{,}22)/150 = 0{,}0144$ trên mỗi đơn vị chiều dài. Dưới tấm ga độ dốc giảm đi $0{,}0392$ trên mỗi mét, nên nó bằng không sau $0{,}0144/0{,}0392 = \qty{0.37}{m}$, tức ở \qty{3.37}{m}. Đến đó dây đã hạ thêm $0{,}0144^2/(2\times 0{,}0392) = \qty{0.26}{cm}$, nên điểm thấp nhất nằm dưới \qty{11.6}{cm}.
:::

::: answer exr:grn-kink-check
(a) và (b) được chứng minh trong lời giải. (c) $\int_0^L G\,\mathrm{d}x' = x(L - x)/2$, nên $u = (w/F_\mathrm{T})\,x(L - x)/2$, chính là @eq:grn-sag.
:::

::: solution exr:grn-kink-check
(a) Tại $x = 0$ thì $x_< = 0$; tại $x = L$ thì $x_> = L$. Trong cả hai trường hợp $G = 0$. Tại $x = x'$ cả hai biểu thức đều cho $x'(L - x')/L$. (b) Khi $x < x'$, $G = x(L - x')/L$ với độ dốc $(L - x')/L$. Khi $x > x'$, $G = x'(L - x)/L$ với độ dốc $-x'/L$. Độ dốc giảm đi $(L - x')/L + x'/L = 1$. (c) Khi $x' < x$ hàm dưới dấu tích phân là $x'(L - x)/L$, cho kết quả $(L - x)x^2/(2L)$. Khi $x' > x$ nó là $x(L - x')/L$, cho kết quả $x(L - x)^2/(2L)$. Tổng là $x(L - x)\bigl[x + (L - x)\bigr]/(2L) = x(L - x)/2$.
:::

## Dựng một hàm Green

::: answer exr:grn-recipe-string
(a) $C = L$ và $G = x_<(L - x_>)/L$. (b) $C = 6L$, và thừa số $6$ triệt tiêu. (c) $u = x(L - x)/2$.
:::

::: solution exr:grn-recipe-string
(a) Với $p = 1$, $C = u_1'u_2 - u_1u_2' = (L - x) + x = L$, nên $G = x_<(L - x_>)/L$. (b) Bây giờ $C = 2\cdot 3(L - x) - 2x\cdot(-3) = 6L$, và $u_1(x_<)\,u_2(x_>) = 6\,x_<(L - x_>)$. Thương vẫn như cũ. Nhân $u_1$ hoặc $u_2$ với một hệ số thì $C$ cũng nhân với đúng hệ số ấy, nên cách dựng không phụ thuộc vào việc ta chọn hai nghiệm với hệ số nào. (c) $u = \int_0^L G(x, x')\,\mathrm{d}x' = x(L - x)/2$ theo @exr:grn-kink-check. Khi đó $u'' = -1$, nên $-u'' = 1$, và $u$ bằng không ở cả hai đầu.
:::

::: answer exr:grn-wire-end
(a) \qty{17.0}{K} và \qty{0.76}{K}. (b) \qty{0.099}{W} vào khối gần, \qty{0.004}{W} vào khối xa. (c) \qty{0.097}{W}. (d) Nó cách bộ nung \qty{25}{cm}, tức ba lần rưỡi độ dài $1/m$.
:::

::: solution exr:grn-wire-end
(a) Với $m = \qty{14.14}{m^{-1}}$ và $kA\,m\sinh mL = 3{,}1416\times 10^{-4}\times 14{,}14\times\sinh 4{,}243 = 0{,}1543$ tính bằng \unit{W/K}, độ tăng nhiệt độ dưới bộ nung là $Q\sinh(0{,}707)\sinh(3{,}536)/0{,}1543 = \qty{17.0}{K}$, và ở \qty{25}{cm} là $Q\sinh(0{,}707)\sinh(0{,}707)/0{,}1543 = \qty{0.76}{K}$. (b) Bên trái $\theta = Q\sinh mx\,\sinh m(L - x')/(kA\,m\sinh mL)$, nên $kA\,\theta'(0) = Q\sinh m(L - x')/\sinh mL = \qty{0.20}{W}\times 0{,}4928 = \qty{0.0986}{W}$. Bên phải, tính cùng cách, được $Q\sinh mx'/\sinh mL = \qty{0.0044}{W}$. (c) Phần còn lại, $0{,}20 - 0{,}0986 - 0{,}0044 = \qty{0.097}{W}$, thoát ra qua mặt ngoài sợi dây. (d) Trên \qty{25}{cm} dây, không khí lấy đi gần hết lượng nhiệt đang đi về phía khối xa: nhiệt độ giảm theo khoảng $e^{-mx}$, mà $e^{-3{,}5} = 0{,}03$.
:::

::: answer exr:grn-free-end
(a) Vòng không có trọng lượng, nên lực kéo của dây lên nó không thể có thành phần hướng lên. (b) $C = F_\mathrm{T}$, nên $G = x_</F_\mathrm{T}$. (c) \qty{24.5}{mm} dưới túi ở \qty{30}{cm}, và ở vòng cũng vậy; \qty{73.6}{mm} dưới túi ở \qty{90}{cm} và ở vòng. (d) Có: $\min(x, x')$ không đổi khi đổi chỗ $x$ và $x'$.
:::

::: solution exr:grn-free-end
(a) Vòng chịu lực kéo của dây và lực đẩy của cột, ngoài ra không còn lực nào đáng kể. Cột nhẵn, nên lực đẩy của nó nằm ngang. Hai lực chỉ cân bằng khi lực kéo cũng nằm ngang, nên $u'(L) = 0$. (b) $u_1 = x$ bằng không ở cột, và $u_2 = 1$ có $u_2' = 0$ ở vòng. Khi đó $C = F_\mathrm{T}(1\cdot 1 - x\cdot 0) = F_\mathrm{T}$, và $G = x_<\cdot 1/F_\mathrm{T}$. Sợi dây chạy thẳng xuống tới túi với độ dốc $F/F_\mathrm{T}$, rồi nằm ngang đến vòng: cái cột gánh toàn bộ trọng lượng. (c) Với $F/F_\mathrm{T} = 0{,}08175$, độ võng dưới túi ở \qty{30}{cm} là $0{,}08175\times\qty{0.30}{m} = \qty{24.5}{mm}$, và sợi dây giữ nguyên độ sâu ấy đến tận vòng. Khi túi ở \qty{90}{cm} độ võng là \qty{73.6}{mm}, gấp ba lần: bây giờ độ dốc $0{,}082$ kéo dài trên một đoạn dài gấp ba. (d) Đáp ứng ở $x$ đối với một túi ở $x'$ là $\min(x, x')/F_\mathrm{T}$, một hàm đối xứng, đúng như phải thế: cả hai hàm trong đồng nhất thức Green đều thỏa mãn $u = 0$ ở cột và $u' = 0$ ở vòng.
:::

## Một đáp ứng biết chờ

::: answer exr:grn-causal-check
(a) $G = \Theta(t - t')\sin\omega_0(t - t')/(m\omega_0)$, với $\omega_0 = \sqrt{k/m}$. (b) Đó là @eq:grn-causal với $\gamma = 0$ và $\omega_\mathrm{d} = \omega_0$. (c) Không; một trong hai bằng không.
:::

::: solution exr:grn-causal-check
(a) Trước $t'$, $G = 0$. Sau $t'$, $G = A\cos\omega_0(t - t') + B\sin\omega_0(t - t')$. Tính liên tục tại $t'$ cho $A = 0$. Bước nhảy $\dot{G}(t'^+) = 1/m$ cho $B\omega_0 = 1/m$. (b) Khi $\gamma = 0$ thừa số $e^{-\gamma(t - t')}$ bằng $1$, và $\omega_\mathrm{d} = \omega_0$. (c) Khi $t > t'$, $G(t, t')$ là một hàm sin, còn $G(t', t)$ là tác dụng ở thời điểm sớm hơn $t'$ của một cú hích ở $t$, nên bằng không. Cả hai điều kiện đều đặt ở lúc bắt đầu, nên các giá trị ở hai đầu trong @eq:stl-green không triệt tiêu nhau.
:::

::: answer exr:grn-ramp-period
(a) và (b) được chứng minh trong lời giải. (c) \qty{7.06}{cm} khi tải tăng trong \qty{0.2}{s}, \qty{6.05}{cm} khi tải tăng trong nửa chu kì. (d) $\sin(\omega_0\tau/2) = \sin\pi = 0$.
:::

::: solution exr:grn-ramp-period
(a) Khi không có giảm chấn, một lực bậc thang đơn vị cho $(1 - \cos\omega_0t)/k$, còn tải tăng dần $F_0t/\tau$ là tổng tích lũy của các bậc thang cỡ $F_0\,\mathrm{d}t'/\tau$. Cộng chúng lại ta được $(F_0/k\tau)(t - \sin\omega_0t/\omega_0)$ trong lúc tải đang tăng. Tải tăng dần rồi dừng ở $\tau$ bằng chính tải tăng dần ấy trừ đi một tải tăng dần y hệt bắt đầu ở $\tau$. Hiệu của chúng là công thức cần tìm, đúng khi $t > \tau$. (b) $\sin\omega_0t - \sin\omega_0(t - \tau) = 2\cos\omega_0(t - \tau/2)\,\sin(\omega_0\tau/2)$, nên dao động có biên độ $(F_0/k)\cdot 2\lvert\sin(\omega_0\tau/2)\rvert/(\omega_0\tau)$. (c) Với $\omega_0 = \qty{7.540}{s^{-1}}$ và $\tau = \qty{0.2}{s}$, ta có $\omega_0\tau/2 = 0{,}754$ và hệ số bằng $0{,}908$, nên điểm sâu nhất là $\qty{3.70}{cm}\times 1{,}908 = \qty{7.06}{cm}$. Với nửa chu kì, $\omega_0\tau/2 = \pi/2$ và hệ số bằng $2/\pi = 0{,}637$, nên điểm sâu nhất là \qty{6.05}{cm}. (d) Khi $\tau = 2\pi/\omega_0$, $\omega_0\tau/2 = \pi$, và dao động có biên độ bằng không. Mỗi bậc thang nhỏ khởi động một dao động, và trong trọn một chu kì các dao động ấy có đủ mọi pha như nhau nên triệt tiêu nhau. Đó cũng là sự triệt tiêu đã gặp với cú đẩy kéo dài trọn một chu kì ở @ex:dlt-square-push.
:::

::: answer exr:grn-laplace
(a) $H(s) = 1/\bigl(m((s + \gamma)^2 + \omega_\mathrm{d}^2)\bigr) = 1/\bigl(m(s^2 + 2\gamma s + \omega_0^2)\bigr)$. (b) $X = F_0H(s)/(\tau s^2)$. (c) Được chứng minh trong lời giải. (d) \qty{0.080}{s}.
:::

::: solution exr:grn-laplace
(a) Biến đổi Laplace của $e^{-\gamma t}\sin\omega_\mathrm{d}t$ là $\omega_\mathrm{d}/\bigl((s + \gamma)^2 + \omega_\mathrm{d}^2\bigr)$, và $\omega_\mathrm{d}^2 + \gamma^2 = \omega_0^2$. Chia cho $m\omega_\mathrm{d}$ ta được $H$. (b) Biến đổi của $t$ là $1/s^2$, nên $X = (F_0/\tau)H(s)/s^2$. (c) Gần $s = 0$, $H = (1/k)\bigl(1 + 2\gamma s/\omega_0^2 + \dots\bigr)^{-1} \approx (1/k)(1 - 2\gamma s/\omega_0^2)$. Vậy $X \approx (F_0/k\tau)\bigl(1/s^2 - (2\gamma/\omega_0^2)/s\bigr)$, có biến đổi ngược là $(F_0/k\tau)(t - 2\gamma/\omega_0^2)$. Các số hạng bị bỏ đi cho những dao động tắt dần, và chúng mất đi theo thời gian. (d) $2\gamma/\omega_0^2 = 2\times 2{,}262/56{,}85 = \qty{0.080}{s}$. Lúc tải thôi tăng, góc xe vẫn còn hơi chưa tới độ lún cuối cùng và vẫn đang đi xuống với tốc độ $F_0/(k\tau)$. Lò xo phải hãm chuyển động ấy lại, và nó chỉ hãm được khi góc xe đã đi quá độ lún cuối cùng. Tải tăng càng chậm, góc xe đi càng chậm và độ vọt lố càng nhỏ, nhưng với mọi $\tau$ vẫn còn lại một chút.
:::

## Thế của một điện tích bất kì

::: answer exr:grn-ball-check
Cả ba phần được chứng minh trong lời giải.
:::

::: solution exr:grn-ball-check
(a) $\partial(1/r)/\partial x = -x/r^3$, vì $\partial r/\partial x = x/r$. Khi đó $\partial^2(1/r)/\partial x^2 = -1/r^3 + 3x^2/r^5 = (3x^2 - r^2)/r^5$. Làm tương tự với $y$ và $z$, tổng là $(3r^2 - 3r^2)/r^5 = 0$. (b) Phép đối xứng gương giữ nguyên khoảng cách và làm hai lần thì trở về chỗ cũ, nên $\lvert\mathbf{r} - \mathbf{r}'^*\rvert = \lvert\mathbf{r}^* - \mathbf{r}'\rvert = \lvert\mathbf{r}' - \mathbf{r}^*\rvert$. Vì thế đổi chỗ $\mathbf{r}$ và $\mathbf{r}'$ không làm thay đổi số hạng nào. (c) Trên tấm $\mathbf{r}^* = \mathbf{r}$, nên $\lvert\mathbf{r} - \mathbf{r}'^*\rvert = \lvert\mathbf{r}^* - \mathbf{r}'\rvert = \lvert\mathbf{r} - \mathbf{r}'\rvert$, và hai số hạng triệt tiêu nhau.
:::

::: answer exr:grn-surface-total
(a) $-q$. (b) Được chứng minh trong lời giải. (c) $\sqrt{99}\,z_0 = 9{,}95\,z_0$. (d) Thông lượng qua một hộp lớn bao quanh cả hai giảm về không.
:::

::: solution exr:grn-surface-total
(a) Một vành tròn bán kính $s$ và bề rộng $\mathrm{d}s$ có diện tích $2\pi s\,\mathrm{d}s$. Vậy tổng là $-q z_0\int_0^\infty s\,(s^2 + z_0^2)^{-3/2}\,\mathrm{d}s = -q z_0\bigl[-(s^2 + z_0^2)^{-1/2}\bigr]_0^\infty = -q z_0/z_0 = -q$. (b) Cũng tích phân ấy lấy tới $s$ cho $-q z_0\bigl(1/z_0 - 1/\sqrt{s^2 + z_0^2}\bigr)$, nên tỉ lệ là $1 - z_0/\sqrt{s^2 + z_0^2}$. (c) Tỉ lệ bằng $0{,}9$ khi $\sqrt{s^2 + z_0^2} = 10\,z_0$, nên $s = \sqrt{99}\,z_0$. (d) Bên dưới tấm điện trường bằng không. Bên trên, ở xa, điện tích và ảnh của nó trông như hai điện tích trái dấu nằm sát nhau, có điện trường giảm theo $1/r^3$, nhanh hơn diện tích tăng. Vì thế thông lượng ra khỏi một hộp lớn bao quanh điện tích và tấm tiến về không, nên điện tích bên trong hộp, gồm $q$ cộng điện tích trên tấm, bằng không.
:::

::: answer exr:grn-corner
(a) Được chứng minh trong lời giải. (b) \qty{2.05e-5}{N}, dọc đường chéo về phía góc. (c) Một tấm cho \qty{2.25e-5}{N}; góc vuông cho $0{,}91$ lần giá trị đó. (d) Các góc $180°/n$ với $n$ nguyên, cần $2n - 1$ điện tích ảnh.
:::

::: hint exr:grn-corner
Đặt các ảnh sao cho mỗi tấm thấy những cặp đối xứng gương: $-q$ ở $(-a, a)$ và ở $(a, -a)$, còn $+q$ ở $(-a, -a)$. Ở câu (b), cộng ba lực như các vectơ: hai lực hút dọc theo hai trục và một lực đẩy dọc theo đường chéo. Ở câu (d), phản xạ các ảnh thêm nhiều lần qua từng tấm, rồi xét xem khi nào chúng khép lại thành một tập hữu hạn.
:::

::: solution exr:grn-corner
(a) Đối với tấm $x = 0$, điện tích $q$ ở $(a, a)$ và ảnh $-q$ ở $(-a, a)$ là hai điểm đối xứng gương, và $-q$ ở $(a, -a)$ với $+q$ ở $(-a, -a)$ cũng vậy. Mỗi cặp cho thế bằng không trên mặt phẳng $x = 0$. Ghép cặp tương tự qua $y = 0$ làm thế bằng không trên mặt phẳng ấy. Trong góc, nơi $x > 0$ và $y > 0$, chỉ có điện tích thật. (b) Đặt $K = q^2/(4\pi\varepsilon_0a^2) = \qty{8.99e-5}{N}$. Mỗi điện tích $-q$ ở khoảng cách $2a$ và hút với lực $K/4$, một lực theo chiều $-x$, một lực theo chiều $-y$. Điện tích $+q$ ở khoảng cách $2\sqrt{2}\,a$ và đẩy với lực $K/8$ dọc đường chéo, hướng ra xa góc, tức $K/(8\sqrt{2}) = 0{,}0884\,K$ theo mỗi trục. Mỗi thành phần khi đó là $(-0{,}25 + 0{,}0884)K = -0{,}1616\,K$, và độ lớn là $\sqrt{2}\times 0{,}1616\,K = 0{,}2286\,K = \qty{2.05e-5}{N}$, hướng về phía góc. (c) Một tấm ở khoảng cách $a$ cho $K/4 = \qty{2.25e-5}{N}$. Góc vuông hút yếu hơn, vì tấm thứ hai còn kéo sang ngang và ảnh thứ ba đẩy ngược lại. (d) Các ảnh là những lần phản xạ của $q$ qua hai tấm, lặp đi lặp lại. Chúng khép lại thành một tập hữu hạn chỉ khi góc chia hết $180°$ một số nguyên lần: góc $90°$ cần ba ảnh, góc $60°$ cần năm ảnh. Với góc $120°$, các ảnh phản xạ sẽ rơi vào bên trong góc, nơi không được phép có thêm điện tích nào.
:::

## Lan ra và truyền đi

::: answer exr:grn-heat-peak
(a) \qty{8.71}{s} và \qty{1.24}{K}. (b) \qty{2.65}{K} ở \qty{4.60}{s}. (c) Độ cao của đỉnh do lượng nhiệt mà thanh chứa cho mỗi kelvin quyết định, chứ không do thanh dẫn nhiệt tốt hay kém.
:::

::: solution exr:grn-heat-peak
(a) $t_\mathrm{p} = (\qty{0.045}{m})^2/(2\times\qty{1.162e-4}{m^2/s}) = \qty{8.71}{s}$. Với $\sqrt{2\pi e} = 4{,}133$, $T_\mathrm{p} = \qty{10}{J}/(\qty{43.35}{J/(K.m)}\times\qty{0.045}{m}\times 4{,}133) = \qty{1.24}{K}$. (b) Với nhôm, $D = 237/(2700\times 897) = \qty{9.79e-5}{m^2/s}$ và $\rho c_pA = \qty{30.4}{J/(K.m)}$. Vậy $t_\mathrm{p} = \qty{4.60}{s}$ và $T_\mathrm{p} = \qty{10}{J}/(\qty{30.4}{J/(K.m)}\times\qty{0.03}{m}\times 4{,}133) = \qty{2.65}{K}$. (c) Trong @eq:grn-heat-peak, hệ số dẫn nhiệt chỉ có mặt qua $D$, và $D$ chỉ quyết định thời điểm. Độ cao cần đến $\rho c_pA$. Một mét khối nhôm chứa \qty{2.42}{MJ} cho mỗi kelvin, còn đồng chứa \qty{3.45}{MJ}, nên cùng \qty{10}{J} làm nhôm nóng hơn. Đỉnh cũng đến muộn hơn, vì $D$ nhỏ hơn.
:::

::: answer exr:grn-lasting-source
(a) Xem lời giải. (b) \qty{3.8}{K} sau \qty{10}{s}, \qty{9.4}{K} sau \qty{60}{s}. (c) Nhiệt mất qua bề mặt và qua hai đầu thanh.
:::

::: solution exr:grn-lasting-source
(a) Hàm delta theo $x$ chọn ra $x' = 0$, còn hàm bậc thang cho $t'$ chạy từ $0$ tới $t$. Tại $x = 0$ hàm mũ bằng $1$, nên $T(0, t) = \frac{P}{\rho c_pA}\int_0^t\frac{\mathrm{d}t'}{\sqrt{4\pi D(t - t')}} = \frac{P}{\rho c_pA}\,\frac{2\sqrt{t}}{\sqrt{4\pi D}} = \frac{P}{\rho c_pA}\sqrt{\frac{t}{\pi D}}$. (b) $P/(\rho c_pA) = \qty{0.0231}{K.m/s}$ và $\pi D = \qty{3.65e-4}{m^2/s}$. Sau \qty{10}{s} độ tăng là $0{,}0231\times\sqrt{10/(3{,}65\times10^{-4})} = \qty{3.8}{K}$, sau \qty{60}{s} là \qty{9.4}{K}. Một chương trình cộng các nhân theo những bước nhỏ của $t'$ cũng cho kết quả ấy. (c) Đoạn thanh bị nóng dài ra như $\sqrt{Dt}$, lượng nhiệt thanh có thể nhận cũng vậy, nên độ tăng cứ lớn dần như $\sqrt{t}$. Trong một thanh thật, bề mặt truyền nhiệt cho không khí, đoạn nóng càng dài thì truyền càng nhiều, và thanh còn dừng lại ở các giá đỡ hay ở hai đầu. Khi đó độ tăng chững lại ở trạng thái dừng của một sợi dây mất nhiệt, @eq:grn-wire-green.
:::

::: answer exr:grn-thunder
(a) \qty{1.0}{km}, và ánh sáng mất \qty{3.4}{\micro s}. (b) Quy tắc đúng tới \qty{3}{\%}. (c) $9{,}5$ đêxiben.
:::

::: solution exr:grn-thunder
(a) Trên thực tế ánh sáng tới ngay lập tức, nên chỗ sét đánh cách $\qty{343}{m/s}\times\qty{3.0}{s} = \qty{1029}{m}$. Ánh sáng đi mất $\qty{1029}{m}/(\qty{3.00e8}{m/s}) = \qty{3.4}{\micro s}$. (b) Âm thanh đi một kilômét mất $\qty{1000}{m}/(\qty{343}{m/s}) = \qty{2.92}{s}$, nên ba giây một kilômét là chậm hơn thật \qty{3}{\%}, đủ tốt khi trời giông. (c) Theo @eq:grn-retarded, áp suất giảm như $1/R$, nên ở khoảng cách gấp ba nó còn một phần ba, và $20\log_{10}3 = 9{,}5$ đêxiben. Qua nhiều kilômét, không khí còn lấy bớt các âm cao, vì thế sấm ở xa thì ì ầm, sấm ở gần thì đanh và giòn.
:::

::: answer exr:grn-flick
(a) Xem lời giải. (b) Một bậc thang cao \qty{5.27}{mm} từ \qty{17.4}{cm} tới \qty{77.4}{cm}, phần còn lại của sợi dây thẳng. (c) Tới \qty{28.5}{ms}.
:::

::: solution exr:grn-flick
(a) Cú búng thật nâng sợi dây lên \qty{5.27}{mm} ở chỗ $\lvert x - 0{,}30\rvert < ct$, cú búng ảnh hạ nó xuống đúng chừng ấy ở chỗ $\lvert x + 0{,}30\rvert < ct$, tính bằng mét. Tại $x = 0$ cả hai điều kiện đều là $0{,}30 < ct$, nên hai bậc thang tới cột cùng lúc và triệt tiêu nhau ở đó tại mọi thời điểm. (b) Ở \qty{15}{ms}, $ct = \qty{0.474}{m}$. Bậc thang thật phủ $-0{,}174 < x < 0{,}774$, bậc thang ảnh phủ $-0{,}774 < x < 0{,}174$. Trên sợi dây, từ $0$ tới \qty{17.4}{cm} có cả hai và chúng triệt tiêu nhau. Từ \qty{17.4}{cm} tới \qty{77.4}{cm} chỉ có bậc thang thật, nên sợi dây lệch \qty{5.27}{mm}. Quá \qty{77.4}{cm} thì chưa bậc nào tới. Mép trái đã dội lại ở cột và bây giờ chạy sang phải, đưa sợi dây về chỗ cũ. (c) Cho tới khi mép phải chạm cột bên phải, lúc $\qty{0.90}{m}/c = \qty{28.5}{ms}$. Sau đó cần thêm một ảnh sau cột bên phải, ở $2L - \qty{0.30}{m} = \qty{2.10}{m}$, rồi ảnh của các ảnh.
:::

::: answer exr:grn-pop-wall
(a) Cách \qty{1.0}{m} sau tường, đối diện quả bóng. (b) Ở \qty{8.25}{ms}, muộn hơn tiếng nổ trực tiếp \qty{2.42}{ms}. (c) Bằng $0{,}71$ độ cao của tiếng nổ trực tiếp. (d) Loại biên quyết định dấu: giữ một giá trị bằng không thì cần dấu ngược lại, giữ một dòng chảy bằng không thì cần cùng dấu.
:::

::: solution exr:grn-pop-wall
(a) Một nguồn và ảnh gương cùng dấu của nó đẩy không khí ở tường từ hai phía như nhau, nên không khí ở đó chỉ chuyển động dọc theo tường. Ảnh nằm sau tường \qty{1.0}{m}, ngay đối diện quả bóng, cách quả bóng \qty{2.0}{m}. (b) Điện thoại cách quả bóng \qty{2.0}{m} dọc theo tường và cách ảnh \qty{2.0}{m} theo phương vuông góc với tường, nên tiếng vọng đi $\sqrt{2{,}0^2 + 2{,}0^2} = \qty{2.83}{m}$ và tới lúc $\qty{2.83}{m}/(\qty{343}{m/s}) = \qty{8.25}{ms}$. Tiếng nổ trực tiếp tới lúc \qty{5.83}{ms}, nên tiếng vọng theo sau \qty{2.42}{ms}. (c) Theo @eq:grn-retarded, độ cao tỉ lệ với $1/R$, nên tiếng vọng cao bằng $2{,}0/2{,}83 = 0{,}71$ tiếng nổ, kém $3{,}0$ đêxiben. (d) Tấm kim loại nối đất giữ thế bằng không, và một cặp điện tích trái dấu cho đúng điều đó trên mặt phẳng giữa chúng. Bức tường cứng giữ dòng không khí đi qua nó bằng không, và một cặp cùng dấu cho điều đó. Một biên mềm giữ áp suất bằng không, như mặt nước nhìn từ bên dưới, sẽ cần một ảnh trái dấu.
:::

## Hàm Green từ các mode

::: answer exr:grn-mode-sum
(a) Xem lời giải. (b) $21$ số hạng, tới $n = 41$. (c) Túi tạo ra một góc gãy, và góc gãy cần đến các sóng ngắn. Một tải trơn cấp cho các sóng ngắn ít hơn.
:::

::: solution exr:grn-mode-sum
(a) Ở giữa dây, $\sin^2(n\pi/2)$ bằng $1$ khi $n$ lẻ và bằng $0$ khi $n$ chẵn. Vậy $G(L/2, L/2) = (2/L)(L/\pi)^2\sum_\mathrm{odd}1/n^2 = (2L/\pi^2)\sum_\mathrm{odd}1/n^2$. Cái lều cho $L/4$, nên tổng bằng $\pi^2/8 = 1{,}2337$. (b) Các số hạng lẻ sau một số lẻ $N$ nào đó cộng lại xấp xỉ $\int_N^\infty\mathrm{d}n/(2n^2) = 1/(2N)$, và phần này phải nhỏ hơn $0{,}01\times 1{,}2337$. Vậy $N > 40{,}5$, và tổng phải chạy tới $n = 41$, tức $21$ số hạng. Một chương trình cho \qty{98.99}{\%} với $20$ số hạng và \qty{99.04}{\%} với $21$. (c) Túi cấp cho mode $n$ tỉ lệ với $\sin(n\pi x'/L)$, đại lượng này không nhỏ đi khi $n$ tăng, và trị riêng cho thừa số $1/n^2$. Một tải trải đều cấp cho mode $n$ tỉ lệ với hệ số sin của nó, bằng $4/(n\pi)$ khi $n$ lẻ, nên các số hạng có thêm một thừa số $1/n$. Một tải gắt cần các sóng ngắn, một tải trơn thì không.
:::

::: answer exr:grn-shake-node
(a) Xem lời giải. (b) Các số hạng triệt tiêu dần, tổng bằng không. (c) Không sinh công nào; sợi dây dao động theo mode 2, có nút ở giữa dây.
:::

::: hint exr:grn-shake-node
Tách $1/(n^2 - 4)$ thành $\frac{1}{4}\bigl(1/(n - 2) - 1/(n + 2)\bigr)$, rồi viết tổng ra tới một số lẻ $N$ nào đó. Các số hạng triệt tiêu nhau từng cặp, phần còn lại dần về không khi $N$ tăng.
:::

::: solution exr:grn-shake-node
(a) Với $k = 2\pi/L$, mẫu số của @eq:grn-modes-omega là $(\pi/L)^2(n^2 - 4)$. Ở giữa dây, $\sin^2(n\pi/2)$ bằng $1$ khi $n$ lẻ và bằng $0$ khi $n$ chẵn, ở mọi tần số, nên các số hạng chẵn biến mất, kể cả số hạng $n = 2$. Vậy $U(L/2) = (F_0/F_\mathrm{T})(2/L)(L/\pi)^2\sum_\mathrm{odd}1/(n^2 - 4)$, đúng là công thức cần tìm. (b) Tới một số lẻ $N$, các số hạng $1/(n - 2)$ là $-1, 1, 1/3, \dots, 1/(N - 2)$, còn các số hạng $1/(n + 2)$ là $1/3, 1/5, \dots, 1/(N + 2)$. Hiệu của chúng là $-1 + 1 - 1/N - 1/(N + 2)$, dần về không. Vậy tổng bằng không, đúng như dạng đóng $\tan\pi = 0$ của @ex:grn-shaker. (c) Công của một lực bằng lực nhân với quãng đường điểm đặt của nó đi được, mà ở đây điểm đặt không chuyển động. Sợi dây không có giảm chấn, nên một dao động đã bắt đầu thì không cần công nào để duy trì. Ở tần số $2f_1$, hai nửa sợi dây dao động theo mode 2, có nút ở giữa. Một sợi dây thật mất đi một chút năng lượng sau mỗi dao động, khi đó điểm giữa chuyển động một chút, và máy rung bù vào phần đã mất.
:::

## Thí nghiệm: sợi dây dưới các tải

::: answer exr:grn-lab-tension
(a) \qty{7.0}{N}. (b) \qty{15.8}{mm} dưới túi, \qty{10.5}{mm} ở giữa dây. (c) Chính xác tới \qty{5}{\%}, tức \qty{0.3}{N}.
:::

::: solution exr:grn-lab-tension
(a) $F_\mathrm{T} = \qty{0.4905}{N}\times\qty{1.20}{m}/(4\times\qty{0.021}{m}) = \qty{7.0}{N}$. (b) Theo @eq:grn-tent-depth, độ võng dưới túi ở \qty{30}{cm} là $(0{,}4905/7{,}0)\times 0{,}30\times 0{,}90/1{,}20$ mét, tức \qty{15.8}{mm}, bằng ba phần tư độ võng ở giữa. Khi đó điểm giữa võng $(0{,}4905/7{,}0)\times 0{,}30\times 0{,}60/1{,}20$ mét, tức \qty{10.5}{mm}, một nửa của \qty{21}{mm}. (c) Lực căng tỉ lệ với $1/d$, nên sai một phần hai mươi mốt ở độ võng là sai một phần hai mươi mốt ở lực căng, \qty{5}{\%}: $F_\mathrm{T} = \qty{7.0}{N}$, xê dịch cỡ \qty{0.3}{N}.
:::
