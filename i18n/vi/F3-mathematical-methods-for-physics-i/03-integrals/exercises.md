---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/03-integrals/exercises.md
source_hash: "e408916f"
translator: agent
reviewed_by: ""
---

## Đại lượng toàn phần và phần tử

::: exercise exr:itg-predict-check {level=1 kind=computation}
Ba định luật lực của @fig:itg-predict là, với $F_1 = \qty{20}{N}$ và $x_1 = \qty{0.10}{m}$: (A) $F = F_1\bigl[1 - (1 - x/x_1)^2\bigr]$, (B) $F = F_1 x/x_1$ và (C) $F = F_1 (x/x_1)^2$. (a) Kiểm tra rằng mỗi lực bắt đầu từ không và kết thúc ở $F_1$. (b) Tìm công của mỗi lực từ $x = 0$ đến $x = x_1$, và so sánh với các dự đoán của bạn. (c) Chứng tỏ rằng công của (A) và (C) cộng lại bằng $F_1 x_1$, và giải thích điều này bằng hình vẽ.
:::

::: exercise exr:itg-strips-curve {level=1 kind=computation}
Với lực (C) của @exr:itg-predict-check, tìm tổng trái và tổng phải của @eq:itg-sum với 4 dải. Công chính xác có nằm giữa chúng không? So sánh trung bình của hai tổng với công chính xác, và cho biết vì sao trung bình này quá lớn.
:::

::: exercise exr:itg-bat {level=2 kind=computation}
Một cây gậy gỗ dài $L = \qty{0.84}{m}$ mảnh ở tay cầm và dày ở đầu xa (@fig:itg-exr-bat). Hãy coi mật độ của gậy là $\lambda(x) = 0{,}30 + 0{,}60(x/L)^2$, tính bằng kg/m, với $x$ tính từ đầu tay cầm. (a) Tìm khối lượng của gậy. (b) Tìm vị trí khối tâm, tính bằng mét và tính theo $L$. (c) Tìm mômen quán tính đối với đầu tay cầm, trục mà người chơi vung gậy quanh đó.
:::

::: figure fig:itg-exr-bat {fig=f3-03-exr-bat width=0.8}
Một cây gậy được coi như một thanh có mật độ tăng dần, và mật độ $\lambda(x)$ từ tay cầm đến đầu xa.
:::

::: exercise exr:itg-hemisphere {level=2 kind=derivation}
Một bán cầu đặc có khối lượng riêng đều và bán kính $R$ đặt úp trên bàn, mặt phẳng ở dưới. Cắt bán cầu thành các đĩa mỏng song song với mặt phẳng đó. (a) Viết bán kính và khối lượng $\mathrm{d}m$ của đĩa ở độ cao $z$. (b) Chứng tỏ rằng khối tâm ở $z = \tfrac38 R$. (c) So sánh với hình nón của @eq:itg-cone-cm, quay sao cho đáy ở dưới. Vật nào có khối tâm thấp hơn, tính theo tỉ lệ với chiều cao của vật, và vì sao?
:::

::: exercise exr:itg-discharge {level=1 kind=computation}
Một tụ điện phóng điện qua một điện trở, và dòng điện giảm theo $I = I_0 e^{-t/\tau}$, với $I_0 = \qty{2.0}{mA}$ và $\tau = \qty{0.50}{s}$. (a) Tìm điện tích chạy qua trong \qty{1.0}{s} đầu tiên. (b) Tìm toàn bộ điện tích chạy qua, dưới dạng một tích phân suy rộng. (c) Bao nhiêu phần điện tích vẫn còn trên tụ điện sau \qty{1.0}{s}?
:::

## Các phương pháp và tích phân suy rộng

::: exercise exr:itg-mean-power {level=1 kind=computation}
(a) Tìm giá trị trung bình của $\sin^2(\omega t)$ trên một chu kì $2\pi/\omega$, với bảng của @sec:itg-techniques và @eq:itg-mean. (b) Một dòng điện $I = I_0\sin(\omega t)$ với $I_0 = \qty{2.0}{A}$ chạy trong một điện trở \qty{10}{\ohm}. Tìm công suất trung bình. (c) Dòng điện không đổi nào cho cùng công suất trung bình?
:::

::: exercise exr:itg-second-moment {level=2 kind=computation}
Với sự phân rã của @ex:itg-mean-life, tìm giá trị trung bình của $t^2$ trên mọi lần phân rã, $\int_0^\infty (t^2/\tau)\,e^{-t/\tau}\,\mathrm{d}t$, bằng tích phân từng phần hai lần. Tìm độ lệch chuẩn của thời gian sống của một hạt nhân. Một hạt nhân sống được $3\tau$ có hiếm không?
:::

::: exercise exr:itg-moon-escape {level=1 kind=computation}
Mặt Trăng có $GM = \qty{4.9028e12}{m^3/s^2}$ và bán kính \qty{1737.4}{km}. (a) Tìm tốc độ để thoát khỏi bề mặt Mặt Trăng. (b) Một tàu thăm dò rời bề mặt Mặt Trăng với tốc độ \qty{3.0}{km/s}, thẳng đứng lên trên. Tìm tốc độ của tàu ở rất xa Mặt Trăng, bỏ qua lực hút của Trái Đất.
:::

::: exercise exr:itg-sheet {level=2 kind=derivation}
Một tấm phẳng mang điện tích $\sigma$ trên một đơn vị diện tích, và rộng đến mức các mép ở rất xa (@fig:itg-exr-sheet). Cắt tấm thành các dải dài mảnh có độ rộng $\mathrm{d}x$, mỗi dải là một sợi dây tích điện với $\lambda = \sigma\,\mathrm{d}x$. (a) Dùng @eq:itg-line-field để viết trường của dải tại $x$ ở một điểm cách tấm một khoảng $d$, và thành phần của trường này vuông góc với tấm. (b) Cộng các dải với dòng cho $1/(a^2 + x^2)$ trong bảng tích phân, và chứng tỏ rằng $E = \sigma/(2\varepsilon_0)$, không chứa $d$. (c) Tìm $E$ với $\sigma = \qty{1.0}{µC/m^2}$.
:::

::: figure fig:itg-exr-sheet {fig=f3-03-exr-sheet width=0.8}
Một tấm tích điện rộng nhìn từ cạnh, được cắt thành các dải mảnh, và trường của một dải tại một điểm ở khoảng cách $d$.
:::

::: exercise exr:itg-wire-potential {level=1 kind=computation}
Sợi dây của @ex:itg-line-field mang \qty{5.0}{nC/m}. Tìm hiệu điện thế giữa hai điểm cách dây \qty{1.0}{cm} và \qty{10}{cm}, với @eq:itg-line-potential. Điểm nào có điện thế cao hơn?
:::

::: exercise exr:itg-rod-gravity {level=2 kind=derivation}
Một thanh mảnh đồng chất có khối lượng $M$ và chiều dài $L$ nằm trên trục $x$ từ $x = d$ đến $x = d + L$, và một vật nhỏ có khối lượng $m$ nằm ở gốc tọa độ (@fig:itg-exr-rod-gravity). (a) Viết lực hút của phần tử $\mathrm{d}x$ của thanh lên vật, và chứng tỏ rằng cả thanh hút với lực $F = GmM/\bigl(d(d + L)\bigr)$. (b) Chứng tỏ rằng $F$ tiến tới lực hút của một chất điểm khi $d$ lớn hơn nhiều so với $L$. (c) Với $L = d$, so sánh $F$ với lực hút của một chất điểm $M$ đặt ở giữa thanh. Lực nào mạnh hơn, và tại sao?
:::

::: figure fig:itg-exr-rod-gravity {fig=f3-03-exr-rod-gravity width=0.7}
Một vật nhỏ ở gốc tọa độ và một thanh mảnh từ $d$ đến $d + L$ trên cùng một đường thẳng, với một phần tử $\mathrm{d}x$ ở $x$.
:::

::: exercise exr:itg-gas-work {level=1 kind=computation}
Một chất khí trong một xilanh giãn nở chậm ở nhiệt độ không đổi, sao cho $pV$ giữ nguyên. Ban đầu $V_1 = \qty{1.00}{L}$ và $p_1 = \const{atm}$, lúc cuối $V_2 = 2V_1$. (a) Viết biểu thức của công do chất khí thực hiện, $\int_{V_1}^{V_2} p\,\mathrm{d}V$, rồi tính công này. (b) Tại sao công này nhỏ hơn $p_1(V_2 - V_1)$?
:::

## Hàm Gauss và máy tính

::: exercise exr:itg-resistors {level=2 kind=computation}
Một cái máy làm ra các điện trở với giá trị trung bình \qty{100.0}{\ohm} và độ lệch chuẩn \qty{1.5}{\ohm}, theo một phân bố chuẩn. Trên hộp ghi "100 ôm, 2 phần trăm". Phần nào của các điện trở nằm ngoài khoảng ghi trên hộp? Máy phải cải thiện đến độ lệch chuẩn nào để 99,73 phần trăm nằm bên trong?
:::

::: exercise exr:itg-helium {level=1 kind=computation}
Tìm tốc độ có xác suất lớn nhất của các nguyên tử heli, có khối lượng mol \qty{4.002602}{g/mol}, ở \qty{300}{K}. So sánh với nitơ ở @ex:itg-nitrogen, và tính tỉ số hai tốc độ chỉ từ hai khối lượng mol.
:::

::: exercise exr:itg-mean-deviation {level=2 kind=derivation}
Giá trị trung bình của $\lvert x - \mu \rvert$ trên một phân bố chuẩn là khoảng cách trung bình từ một số đọc đến giá trị trung bình. (a) Dùng tính đối xứng của @eq:itg-normal để viết giá trị này thành hai lần một tích phân từ $\mu$ đến vô cùng. (b) Tìm tích phân đó bằng phép đổi biến $u = (x - \mu)^2$, và chứng tỏ rằng khoảng cách trung bình là $\sigma\sqrt{2/\pi}$. (c) Trong một bộ số đọc, khoảng cách trung bình đến giá trị trung bình là \qty{0.040}{s}. Ước lượng $\sigma$.
:::

::: exercise exr:itg-rope {level=2 kind=context}
Tải làm đứt dây của một lô dây leo núi tuân theo một phân bố chuẩn với giá trị trung bình \qty{12.0}{kN} và độ lệch chuẩn \qty{0.80}{kN}. Một cú rơi đặt lên dây một tải \qty{9.6}{kN}. Tỉ lệ dây bị đứt là bao nhiêu? Diện tích nằm ngoài ba độ lệch chuẩn là 0,27 phần trăm; tại sao đó không phải là câu trả lời?
:::

::: exercise exr:itg-air-half {level=2 kind=data}
Áp suất ở một độ cao là trọng lượng của không khí phía trên một mét vuông ở đó. Vậy một nửa không khí nằm dưới độ cao mà tại đó áp suất là $p_0/2$. Dùng các áp suất của bộ dữ liệu `ussa1976`, \qty{54048.3}{Pa} ở \qty{5}{km} và \qty{47217.6}{Pa} ở \qty{6}{km}, để tìm độ cao này bằng một đường thẳng giữa hai hàng. So sánh với @fig:itg-air-column b.
:::

::: exercise exr:itg-pendulum {level=3 kind=computation}
Một con lắc dài $L$ dao động với biên độ $\theta_0$ có chu kì
$$ T = 4\sqrt{\frac{L}{g}}\,K , \qquad K = \int_0^{\pi/2} \frac{\mathrm{d}\varphi}{\sqrt{1 - k^2\sin^2\varphi}} , \qquad k = \sin\frac{\theta_0}{2} . $$
(a) Chứng tỏ rằng $T$ tiến tới $2\pi\sqrt{L/g}$ khi biên độ nhỏ. (b) Với $\theta_0 = 90^\circ$, tìm $K$ bằng quy tắc Simpson với 2 dải và với 4 dải. Ước lượng sai số của kết quả thứ hai từ hiệu của hai kết quả. (c) Chu kì ở $90^\circ$ dài hơn chu kì của dao động hẹp bao nhiêu phần trăm (@fig:itg-exr-pendulum)?
:::

::: figure fig:itg-exr-pendulum {fig=f3-03-exr-pendulum width=0.8}
Hàm dưới dấu tích phân của $K$ cho một dao động $90^\circ$ theo $\varphi$, với năm giá trị mà quy tắc Simpson với 4 dải dùng. Đường nét đứt là hàm dưới dấu tích phân cho một dao động nhỏ.
:::

## Các bài toán có số liệu và nhiều bước hơn

::: exercise exr:itg-braking {level=1 kind=computation}
Một người đi xe đạp phanh lại, và một đồng hồ xe đạp ghi tốc độ mỗi \qty{0.5}{s} (@fig:itg-exr-braking): 8,0; 7,3; 6,5; 5,6; 4,6; 3,5; 2,4; 1,2 và \qty{0}{m/s}. (a) Tìm quãng đường phanh bằng quy tắc hình thang. (b) Tìm lại quãng đường này bằng quy tắc Simpson. (c) Tìm quãng đường nếu xe giảm tốc đều từ \qty{8.0}{m/s} đến lúc dừng trong cùng khoảng thời gian. Từ đồ thị, hãy cho biết tại sao người đi xe đạp đi xa hơn.
:::

::: figure fig:itg-exr-braking {fig=f3-03-exr-braking width=0.7}
Tốc độ của một chiếc xe đạp đang phanh theo thời gian, đọc mỗi \qty{0.5}{s}, và đường thẳng ứng với chuyển động giảm tốc đều từ số đọc đầu tiên đến số đọc cuối cùng.
:::

::: exercise exr:itg-lab-heat {level=2 kind=data}
Dùng phần mất đi của @lab:itg-rubber-band, \qty{0.3630}{J} trong một chu trình tăng tải và giảm tải. (a) Dây chun trả lại bao nhiêu phần của công thực hiện lên nó? (b) Dây chun có khối lượng \qty{5.0}{g}; lấy nhiệt dung riêng của cao su là \qty{1.9}{kJ/(kg K)}. Một chu trình làm dây chun ấm lên bao nhiêu, nếu không có nhiệt thoát ra ngoài? (c) Sau 20 chu trình nhanh, áp dây chun lên môi, bạn có thấy nó ấm lên không? Lấy độ thay đổi nhiệt độ nhỏ nhất mà bạn cảm thấy được là khoảng \qty{0.5}{K}.
:::

::: exercise exr:itg-lab-uncertainty {level=2 kind=data}
Trong @lab:itg-rubber-band, độ bất định của $W_\text{in}$ là \qty{0.016}{J}, từ các số đọc độ giãn tới \qty{1}{mm}. (a) Số đọc nào góp phần nhiều nhất, và tại sao? (b) Tìm $\sigma_W$ nếu ở tải lớn nhất bạn dùng kính lúp để đọc tới \qty{0.5}{mm} và các số đọc khác tới \qty{1}{mm} như trước. (c) Tìm $\sigma_W$ nếu mọi số đọc đều tới \qty{1}{mm} nhưng tải tăng theo 16 bước \qty{100}{g}. Thay đổi nào có ích? Còn thay đổi kia thì cải thiện điều gì?
:::

::: exercise exr:itg-richardson {level=2 kind=derivation}
Dùng $\int_0^\pi \sin x\,\mathrm{d}x = 2$ để thử các quy tắc. (a) Tìm các tổng hình thang $T_2$ và $T_4$ với 2 và 4 dải, và sai số của chúng. Tỉ số của các sai số có gần với 4 mà @eq:itg-rule-errors dự đoán không? (b) Sai số của $T$ vào khoảng $Ch^2$. Dùng hai tổng để khử sai số này, và chứng tỏ rằng $(4T_4 - T_2)/3$ gần với 2. (c) Chứng tỏ rằng tổ hợp này là quy tắc Simpson với 4 dải, với mọi hàm.
:::

::: exercise exr:itg-monte-carlo {level=3 kind=derivation}
Chọn $N$ điểm ngẫu nhiên, rải đều trên một hình vuông đơn vị. Tỉ lệ các điểm nằm trong phần tư hình tròn bán kính 1 tiến tới $\pi/4$, nên 4 lần tỉ lệ đó là một ước lượng của $\pi$. (a) Tìm độ lệch chuẩn của ước lượng này với $N$ điểm. (b) Cần bao nhiêu điểm để ước lượng của $\pi$ có độ lệch chuẩn 0,001? (c) Quy tắc hình thang trên $\int_0^1 4/(1 + x^2)\,\mathrm{d}x = \pi$ có sai số $-1/(6n^2)$ với $n$ dải. Cần bao nhiêu dải để sai số không quá 0,001? Từ đó, bạn nghĩ gì về việc lấy mẫu cho một tích phân một biến?
:::
