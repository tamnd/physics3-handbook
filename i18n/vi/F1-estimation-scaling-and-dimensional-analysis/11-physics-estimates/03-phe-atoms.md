---
title: Ước lượng từ nguyên tử
source: content/F1-estimation-scaling-and-dimensional-analysis/11-physics-estimates/03-phe-atoms.md
source_hash: "a1e316ba"
translator: agent:f1
reviewed_by: ""
---

Chương 2 đã tìm kích thước của nguyên tử hydro từ ba hằng số. Cũng vài hằng số đó quyết định các tính chất của vật chất thông thường. Chúng cho biết một kim loại nặng đến đâu, năng lượng nào giữ nó lại với nhau, nó cứng đến đâu và âm truyền trong nó nhanh đến đâu. Mục này ước lượng từng tính chất đó cho sắt, trong vài dòng, và so sánh các ước lượng với các giá trị đo.

## Nguyên tử và năng lượng của nó

Một electron bị giữ trong một vùng có kích thước $r$ có động năng vào khoảng $\hbar^{2}/(2 m_\mathrm{e} r^{2})$ và thế năng điện $-e^{2}/(4\pi\varepsilon_0 r)$. @sec:oom-natural-scales đã tìm ra rằng tổng nhỏ nhất ở bán kính Bohr, $a_0 = \qty{0.0529}{nm}$, nơi nó bằng $-13.6$ eV. @fig:phe-atom vẽ hai phần và tổng của chúng.

::: figure fig:phe-atom {fig=f1-11-atom width=0.8}
Năng lượng của electron trong nguyên tử hydro khi bị giữ trong một vùng có kích thước $r$, tính bằng electronvôn, theo $r$ đo bằng đơn vị $a_0$. Đường nét đứt là động năng, $\hbar^{2}/(2 m_\mathrm{e} r^{2})$, còn đường chấm là thế năng điện, $-e^{2}/(4\pi\varepsilon_0 r)$. Tổng của chúng có giá trị nhỏ nhất, $-13.6$ eV, tại $r = a_0$.
:::

Hai con số ra từ sự cân bằng này: một độ dài gần 0,05 nm và một năng lượng gần 10 eV. Các nguyên tử có nhiều electron thì lớn hơn, vì các electron ngoài cùng của chúng bị giữ lỏng hơn, và các liên kết của chúng giữ với một phần của năng lượng đó. Một **ước lượng Weisskopf** tìm một tính chất của vật chất từ $\hbar$, $m_\mathrm{e}$, $e$, $\varepsilon_0$ và khối lượng của các hạt nhân [@weisskopf1975]. Nó bỏ qua các con số gần 1. Các quy tắc của nó ngắn. Các nguyên tử của chất rắn chạm nhau, và chúng nằm cách nhau vài $a_0$, khoảng 0,25 nm. Một liên kết giữ với vài electronvôn.

## Khối lượng riêng của chất rắn

Mỗi nguyên tử có khối lượng $A m_\mathrm{u}$ chiếm một hình lập phương có cạnh $d$, khoảng cách giữa các nguyên tử. Vậy khối lượng riêng là
$$ \rho \approx \frac{A m_\mathrm{u}}{d^{3}} . $$ {#eq:phe-density}
Với $d = \qty{0.25}{nm}$, $m_\mathrm{u}/d^{3} = \qty{106}{kg/m^3}$, và khối lượng riêng của một chất rắn vào khoảng 100 kg/m³ nhân với số khối $A$ của nó. Với nhôm, có $A = 27$, ta được 2900 kg/m³. Số khối chạy từ 7 đến khoảng 240, trong khi $d$ ít thay đổi, nên ước lượng đặt mọi chất rắn trong khoảng từ 700 đến $\qty{25000}{kg/m^3}$.

## Độ cứng và tốc độ âm

Để nén một chất rắn, bạn phải đẩy các nguyên tử của nó lại gần nhau hơn, chống lại năng lượng của các liên kết. Suất nén khối $B$ cho biết việc đó khó đến đâu: một áp suất $\Delta p$ làm thể tích thay đổi một phần $\Delta V/V = -\Delta p/B$. Đơn vị của nó là pascal, một năng lượng trên một đơn vị thể tích. Năng lượng trên một đơn vị thể tích duy nhất của chất rắn là năng lượng của một liên kết trên thể tích của một nguyên tử, nên
$$ B \approx \frac{E_\mathrm{b}}{d^{3}} . $$ {#eq:phe-bulk}
Một sóng âm trong chất rắn có tốc độ $c \approx \sqrt{B/\rho}$, từ độ cứng và quán tính. Nó có dạng của tốc độ âm trong chất khí, @eq:dan-sound, với $B$ ở vị trí của $p$.

::: example ex:phe-iron (Sắt từ các hằng số)
Hãy ước lượng khối lượng riêng, suất nén khối và tốc độ âm của sắt, và so sánh chúng với các giá trị đo.

*Dữ liệu vào.* $A = 55.85$, $m_\mathrm{u} = \const[4]{m_u}$, $d = \qty{0.25}{nm}$, và năng lượng giữ mỗi nguyên tử trong kim loại, $E_\mathrm{b} = \qty{4.28}{eV}$ [@kittel2005].

*Khối lượng riêng.* Theo @eq:phe-density, $\rho = 55.85 \times \qty{1.661e-27}{kg}/(\qty{2.5e-10}{m})^{3} = \qty{5900}{kg/m^3}$.

*Độ cứng.* Theo @eq:phe-bulk, $B = \qty{6.86e-19}{J}/\qty{1.56e-29}{m^3} = \qty{4.4e10}{Pa}$.

*Tốc độ.* $c = \sqrt{B/\rho} = \qty{2.7}{km/s}$.

*Kiểm tra.* Sắt có $\rho = \qty{7874}{kg/m^3}$ và $B = \qty{1.68e11}{Pa}$ [@kittel2005], nên $\sqrt{B/\rho} = \qty{4.6}{km/s}$. Các ước lượng thấp hơn theo các hệ số 1,3, 3,8 và 1,7, và cả ba đều nằm trong phạm vi hệ số 4.
:::

::: figure fig:phe-iron {fig=f1-11-iron width=0.8}
Các ước lượng Weisskopf của khối lượng riêng, suất nén khối và tốc độ âm của sắt, trên một trục logarit. Mỗi ước lượng được tính theo phần của giá trị đo của Kittel. Một điểm ở 1 sẽ là chính xác. Dải tô màu chạy từ một phần ba đến ba lần giá trị đo.
:::

@fig:phe-iron đặt ba tỉ số trên một trục logarit. Độ cứng sai nhiều nhất, vì @eq:phe-bulk dùng độ sâu của năng lượng liên kết chứ không dùng độ cong của nó. Với hầu hết các chất rắn, liên kết cứng hơn mức độ sâu của nó cho biết, theo một hệ số vài lần. Các ước lượng không có con số tự do nào, và tất cả đều gần các giá trị đo.

## Độ bền của đá

Cùng ước lượng đó cho một cận của độ bền của chất rắn. Để làm nó vỡ, bạn phải kéo các nguyên tử của nó ra xa nhau, chống lại một ứng suất gần bằng suất nén khối. Một tinh thể hoàn hảo sẽ vỡ gần $B/10$, khoảng $\qty{1e10}{Pa}$. Đá chảy ở $\qty{3e8}{Pa}$, nhỏ hơn 30 lần. Đá thật có các hạt và các vết nứt nhỏ, và một vết nứt dồn ứng suất của một vùng lớn lên vài liên kết ở đầu của nó. Vì vậy độ bền của đá không suy ra được từ các hằng số, và @sec:phe-mountains đã phải lấy nó từ các phép đo. Một ngọn núi bằng tinh thể hoàn hảo trên Trái Đất có thể cao gần 400 km.

::: check chk:phe-atoms
1. Theo @eq:phe-density, hãy ước lượng khối lượng riêng của đồng, với $A = 63.5$.
2. Hãy chứng tỏ từ @eq:phe-density và @eq:phe-bulk rằng $c \approx \sqrt{E_\mathrm{b}/(A m_\mathrm{u})}$. Từ $A = 9$ đến $A = 225$, với cùng $E_\mathrm{b}$, $c$ thay đổi theo hệ số nào?
3. Hãy tìm suất nén khối của một chất rắn có các liên kết 1 eV và $d = \qty{0.3}{nm}$.
:::
