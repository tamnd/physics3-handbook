---
title: Kích thước, khối lượng và nhiệt độ
source: content/A1-astronomy/07-the-sun-as-a-star/02-str-size-mass-temp.md
source_hash: "c6d3e673"
translator: agent:m1ch08
reviewed_by: ""
---

Độ trưng ở @sec:str-solar-constant cần một thông lượng và một khoảng cách. Còn ba con số nữa mô tả Mặt Trời như một ngôi sao: nó lớn đến đâu, nó chứa bao nhiêu vật chất, và bề mặt của nó nóng đến đâu. Mỗi con số đến từ một phép đo của một chương trước: một góc trên bầu trời, quỹ đạo của Trái Đất, và định luật của vật đen. Với đơn vị thiên văn tính bằng mét, cả ba chuyển được thành đơn vị SI.

## Bán kính

Đĩa Mặt Trời phủ khoảng nửa độ, như bài thực hành lỗ kim ở @sec:ems-shadow-lab đã cho thấy. Ở khoảng cách trung bình 1 au, đường kính góc của nó là $\qty{31.97}{′}$, nên bán kính góc của nó là $s_\odot = \qty{959.2}{″}$. Quỹ đạo của Trái Đất không đúng là một đường tròn, nên góc này thay đổi trong năm: $\qty{32.52}{′}$ ở điểm cận nhật vào đầu tháng 1, và $\qty{31.45}{′}$ ở điểm viễn nhật vào đầu tháng 7. Nhìn từ Trái Đất, Mặt Trời chắn một góc nhỏ, và @eq:ems-small-angle biến góc đó thành một độ dài, @fig:str-radius:
$$ R_\odot = s_\odot \, d , $$ {#eq:str-radius}
với $s_\odot$ tính bằng radian và $d$ là khoảng cách đến Mặt Trời.

::: figure fig:str-radius {fig=a1-07-radius width=0.8}
Bán kính của Mặt Trời từ góc của nó. Nhìn từ Trái Đất ở khoảng cách $d$, bán kính $R_\odot$ chắn bán kính góc $s_\odot$, và $R_\odot = s_\odot d$ với một góc nhỏ. Không theo tỉ lệ: ở 1 au góc này là $\qty{0.27}{°}$.
:::

::: example ex:str-radius (Bán kính của Mặt Trời)
Ở khoảng cách trung bình $d = \const{au}$, Mặt Trời có bán kính góc $s_\odot = \qty{959.2}{″}$. Tìm bán kính của nó tính bằng mét, theo bán kính Trái Đất và theo bán kính Sao Mộc. Lấy $R_\oplus = \qty{6378}{km}$ và $\qty{71492}{km}$ cho bán kính xích đạo của Sao Mộc.

Một giây cung bằng $\pi/648000$ radian, nên $s_\odot = 959.2 \times \pi/648000 = \qty{4.650e-3}{rad}$. Theo @eq:str-radius,
$$ R_\odot = \qty{4.650e-3}{rad} \times \const{au} = \qty{6.956e8}{m} . $$
Đó là $\qty{6.956e8}{m} / \qty{6.378e6}{m} = 109$ bán kính Trái Đất, và $\qty{6.956e8}{m} / \qty{7.149e7}{m} = 9.73$ bán kính Sao Mộc. Một hàng 109 Trái Đất sẽ trải hết bán kính Mặt Trời, và 218 Trái Đất trải hết đĩa của nó.
:::

IAU lấy $R_\odot = \qty{6.957e8}{m}$ làm bán kính danh định của Mặt Trời [@prsa2016]. Giá trị này dựa trên các phép đo mép đĩa và trên các dao động của Mặt Trời, cho $\qty{695658}{km} \pm \qty{140}{km}$ đối với bán kính tại nơi ánh sáng thoát ra [@haberreiter2008]. Một quả cầu khí không có bề mặt cứng. Mép của nó trông sắc nét vì khí chuyển từ đục sang trong suốt trong vòng vài trăm kilômét, nhỏ hơn $\qty{0.5}{″}$ ở khoảng cách của chúng ta. Bán kính là nơi phát ra ánh sáng mà ta thấy, và một mục sau của chương này xem xét lớp đó.

@fig:str-planets đặt Mặt Trời bên cạnh các hành tinh theo cùng một tỉ lệ. Sao Mộc, hành tinh lớn nhất, xếp được khoảng mười lần dọc theo đường kính Mặt Trời, còn Trái Đất chỉ là một chấm.

::: figure fig:str-planets {fig=a1-07-planets width=1}
Mặt Trời và tám hành tinh vẽ theo cùng một tỉ lệ, theo bán kính xích đạo của chúng. Chỉ mép Mặt Trời vừa trên trang; cả đĩa của nó sẽ cao gấp 7,3 lần dải hình. Khoảng cách giữa các hành tinh không theo tỉ lệ: ở tỉ lệ này Trái Đất sẽ cách Mặt Trời khoảng 27 m.
:::

## Khối lượng

Trái Đất đi quanh Mặt Trời trong một năm thiên văn, $T = \qty{365.256}{d}$, trên một quỹ đạo gần tròn bán kính $a = \qty{1}{au}$. Khối lượng của Trái Đất bằng ba phần triệu khối lượng Mặt Trời, nên theo @eq:kep-mass, chỉ riêng quỹ đạo này đã cân được Mặt Trời:
$$ G M_\odot = \frac{4\pi^2 a^3}{T^2} = \frac{4\pi^2 \times (\const{au})^3}{(\qty{3.15581e7}{s})^2} = \qty{1.3271e20}{m^3/s^2} . $$
Các quỹ đạo của các hành tinh và của các tàu vũ trụ cho tích $GM_\odot$ đến mười chữ số, $\qty{1.32712440e20}{m^3/s^2}$, và IAU dùng giá trị này làm giá trị danh định [@prsa2016]. Hằng số $G$ chỉ được biết đến 22 phần triệu [@mohr2025], nên khối lượng tính bằng kilôgam cũng được biết đến cùng tỉ lệ đó:
$$ M_\odot = \frac{\qty{1.32712440e20}{m^3/s^2}}{\const{G}} = \qty{1.98841e30}{kg} . $$

Đó là 332 946 lần khối lượng Trái Đất, và 1048 lần khối lượng Sao Mộc. Cả tám hành tinh gộp lại chứa 0,134 phần trăm khối lượng Mặt Trời, và Sao Mộc chiếm hơn hai phần ba trong số đó. Mặt Trời chiếm 99,87 phần trăm vật chất của Hệ Mặt Trời. Mỗi hành tinh chuyển động trong trường hấp dẫn của nó, và mỗi hành tinh chỉ là một hiệu chỉnh nhỏ.

## Khối lượng riêng trung bình

Với khối lượng và bán kính của nó, Mặt Trời có thể được so sánh với các vật mà ta biết.

::: example ex:str-density (Khối lượng riêng trung bình của Mặt Trời)
Tìm khối lượng riêng trung bình của Mặt Trời từ $M_\odot = \qty{1.988e30}{kg}$ và $R_\odot = \qty{6.957e8}{m}$, và so sánh nó với nước, $\qty{1000}{kg/m^3}$, và với Trái Đất, $\qty{5514}{kg/m^3}$.

Thể tích là $V = \frac{4}{3}\pi R_\odot^3 = \frac{4}{3}\pi \times (\qty{6.957e8}{m})^3 = \qty{1.410e27}{m^3}$, gấp 1,30 triệu lần thể tích Trái Đất. Khối lượng riêng trung bình là
$$ \rho = \frac{M_\odot}{V} = \frac{\qty{1.988e30}{kg}}{\qty{1.410e27}{m^3}} = \qty{1410}{kg/m^3} . $$
Khối lượng riêng của Mặt Trời gấp 1,41 lần của nước, gần bằng của mật ong, và bằng một phần tư của Trái Đất.
:::

Khối lượng riêng trung bình của Mặt Trời gần bằng của Sao Mộc, $\qty{1326}{kg/m^3}$, và thấp hơn nhiều so với của Trái Đất. Tuy vậy Mặt Trời không phải là chất lỏng. Nó là chất khí từ ngoài vào tận tâm, nóng đến mức các nguyên tử của nó đã mất phần lớn electron. Khối lượng riêng của nó còn lâu mới đồng đều: gần tâm, khí đặc hơn chì, còn ở mép nhìn thấy được, nó loãng hơn hàng nghìn lần so với không khí ta thở. Một mục sau của chương này tìm xem trọng lượng của khí nén nó về phía tâm như thế nào.

## Nhiệt độ của bề mặt

Ánh sáng của Mặt Trời rời một mặt cầu bán kính $R_\odot$, có diện tích $4\pi R_\odot^2$. Chia độ trưng cho diện tích này, ta được công suất rời mỗi mét vuông của bề mặt. Theo @eq:bbr-stefan, một vật đen ở nhiệt độ $T$ phát ra $\sigma T^4$ từ mỗi mét vuông. Vậy ta có thể hỏi: một quả cầu đen có kích thước của Mặt Trời phải có nhiệt độ bao nhiêu để phát ra độ trưng của Mặt Trời? Đó là **nhiệt độ hiệu dụng** $T_\mathrm{eff}$ của một ngôi sao, được định nghĩa bởi
$$ L = 4\pi R^2 \sigma T_\mathrm{eff}^4 . $$ {#eq:str-luminosity-radius}
Với $L$ và $R$ cho trước, vế phải tăng theo $T_\mathrm{eff}$ và đi qua mỗi giá trị đúng một lần, nên có đúng một nhiệt độ dương thỏa mãn:
$$ T_\mathrm{eff} = \left( \frac{L}{4\pi R^2 \sigma} \right)^{1/4} . $$ {#eq:str-teff}

::: example ex:str-teff (Nhiệt độ hiệu dụng của Mặt Trời)
Tìm nhiệt độ hiệu dụng của Mặt Trời từ $L_\odot = \qty{3.828e26}{W}$ và $R_\odot = \qty{6.957e8}{m}$. Độ trưng được biết đến 0,04 phần trăm và bán kính đến 0,02 phần trăm. $T_\mathrm{eff}$ được biết chính xác đến đâu?

Thông lượng ở bề mặt là $L_\odot/(4\pi R_\odot^2) = \qty{3.828e26}{W} / (4\pi \times (\qty{6.957e8}{m})^2) = \qty{6.294e7}{W/m^2}$. Theo @eq:str-teff,
$$ T_\mathrm{eff} = \left( \frac{\qty{6.294e7}{W/m^2}}{\const{sigma}} \right)^{1/4} = \qty{5772}{K} . $$
Căn bậc bốn chia sai số tương đối cho 4, và $R^2$ nằm dưới dấu căn làm sai số đó giảm một nửa. Vậy $L$ góp $0.04/4 = 0.01$ phần trăm vào sai số của $T_\mathrm{eff}$, và $R$ góp $0.02/2 = 0.01$ phần trăm. Hai sai số độc lập với nhau, nên chúng được cộng theo căn bậc hai của tổng bình phương, thành 0,014 phần trăm, tức $\qty{0.8}{K}$.
:::

Q1 đã tìm được cùng nhiệt độ đó từ hằng số mặt trời, ở @ex:bbr-sun-temperature. IAU lấy $T_\mathrm{eff} = \qty{5772}{K}$ làm nhiệt độ danh định của Mặt Trời [@prsa2016]. Mỗi mét vuông của Mặt Trời phát ra $\qty{63}{MW}$, công suất của một nhà máy điện nhỏ, từ một diện tích cỡ một cái bàn làm việc.

Nhiệt độ hiệu dụng là một định nghĩa, không phải số đọc của một nhiệt kế. Nó cho biết một vật đen phải nóng đến đâu để phát ra cùng công suất từ cùng diện tích. Mặt Trời có phải là vật đen không? @fig:str-spectrum đặt phổ của ánh sáng Mặt Trời, đo phía trên không khí, bên cạnh đường cong của một vật đen ở $\qty{5772}{K}$, quy về khoảng cách của Trái Đất. Hai đường khớp nhau về hình dạng tổng thể và về diện tích bên dưới chúng, tức hằng số mặt trời. Chúng khác nhau ở chi tiết. Dưới khoảng $\qty{400}{nm}$, Mặt Trời phát ra ít hơn đường cong, và phổ của nó có nhiều chỗ lõm hẹp, đó là các vạch hấp thụ mà Chương 5 giải thích.

::: figure fig:str-spectrum {fig=a1-07-spectrum width=1}
Phổ của ánh sáng Mặt Trời phía trên không khí, theo phổ chuẩn ASTM E-490 [@astm2000], và đường cong của một quả cầu đen có bán kính bằng Mặt Trời ở $\qty{5772}{K}$, nhìn từ $\qty{1}{au}$ (nét đứt). Đồ thị cho thấy từ 0,2 đến $\qty{2.5}{\micro m}$; toàn bộ phổ đo được, kéo dài đến vùng hồng ngoại xa, có diện tích $\qty{1366}{W/m^2}$, giá trị cũ của hằng số mặt trời mà phổ được chuẩn theo, còn đường cong có diện tích $\sigma T_\mathrm{eff}^4 (R_\odot/\qty{1}{au})^2 = \qty{1361}{W/m^2}$. Các con số ở phía trên cho phần của công suất đo được trong mỗi dải: 8 phần trăm trong vùng tử ngoại, 39 phần trăm trong ánh sáng khả kiến từ 0,4 đến $\qty{0.7}{\micro m}$, và 53 phần trăm trong vùng hồng ngoại.
:::

Định luật Wien đặt đỉnh của đường cong $\qty{5772}{K}$ ở $\lambda = \qty{2.898e-3}{m K} / \qty{5772}{K} = \qty{502}{nm}$, trong vùng lam lục. Mặt Trời không có màu lục. Mắt thấy tổng của mọi màu, và ánh sáng của Mặt Trời trải khắp dải khả kiến, từ tím đến đỏ, không có màu nào vượt hẳn các màu khác. Phía trên không khí, tổng này trông có màu trắng. Nhiệt độ $\qty{5772}{K}$ là nhiệt độ của một lớp của bề mặt. Bên trong Mặt Trời nóng hơn, và @sec:str-energy-source hỏi điều gì giữ cho nó nóng.

::: check chk:str-size-mass-temp
1. Mặt Trăng và Mặt Trời có kích thước góc gần như bằng nhau. Mặt Trời ở xa gấp 389 lần. Bán kính của nó lớn gấp bao nhiêu lần?
2. Vào tháng 7, Trái Đất ở xa Mặt Trời hơn khoảng cách trung bình 1,7 phần trăm. Khi đó đĩa Mặt Trời lớn hơn hay nhỏ hơn, và hơn kém một tỉ lệ bao nhiêu?
3. Vì sao khối lượng của Mặt Trời tính bằng kilôgam có sai số tương đối lớn hơn tích $GM_\odot$?
4. Một ngôi sao có cùng bán kính với Mặt Trời và có nhiệt độ hiệu dụng gấp đôi. Độ trưng của nó gấp bao nhiêu lần?
5. Một ngôi sao có độ trưng bằng Mặt Trời và bán kính gấp đôi. Tìm nhiệt độ hiệu dụng của nó.
:::
