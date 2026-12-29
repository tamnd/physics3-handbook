---
title: Nhiễu bắn
source: content/E2-electronics/07-noise/03-nse-shot.md
source_hash: "76edc247"
translator: agent
reviewed_by: ""
---

Một dòng điện trông đều đặn trên đồng hồ đo là một dòng các electron riêng lẻ. Trong một điốt quang, mỗi electron được giải phóng bởi một photon của riêng nó, vào một thời điểm không phụ thuộc vào các electron khác. Có những micrô giây mang tới nhiều hơn vài electron, có những micrô giây ít hơn vài electron. Vì thế chính dòng điện có nhiễu, dù không có điện trở nào cả. Năm 1918, Walter Schottky tiên đoán nhiễu này cho dòng điện của một đèn điện tử [@schottky1918]. Ông gọi nó là hiệu ứng bắn, theo tên những viên chì nhỏ trong một viên đạn súng săn.

## Đếm các điện tích

::: figure fig:nse-shot-pulses {fig=e2-07-shot-pulses width=1}
Một dòng điện gồm các điện tích riêng lẻ đi qua vào những thời điểm ngẫu nhiên, mô phỏng. (a) Trung bình 10 điện tích mỗi mili giây: mỗi điện tích tạo một xung riêng, và dòng điện trong mỗi mili giây tản mát khoảng 30 %. (b) Trung bình 1000 điện tích mỗi mili giây: các xung hòa vào nhau thành một dòng đều với nhiễu khoảng 3 %. Nhiễu tuyệt đối tăng mười lần, nhưng giá trị trung bình tăng một trăm lần.
:::

@fig:nse-shot-pulses cho thấy ý tưởng. Các điện tích đi qua một khe hở vào những thời điểm ngẫu nhiên, mỗi điện tích độc lập với các điện tích khác. Hãy đếm chúng trong những cửa sổ có cùng độ dài. Một cửa sổ đáng lẽ chứa trung bình 10 thì ở chỗ này chứa 7, ở chỗ khác chứa 13. Những số đếm như thế tuân theo thống kê Poisson của các sự kiện độc lập: phương sai của chúng bằng giá trị trung bình. Vậy một số đếm trung bình $N$ tản mát cỡ $\sqrt{N}$, và độ tản mát tương đối $1/\sqrt{N}$ giảm khi dòng điện tăng.

::: derivation der:nse-shot (Nhiễu bắn của một dòng điện) {lean="none: physics3-lean does not state the shot noise of a Poisson current yet; it is asked for, with the noise bandwidth of a moving average"}
Một dòng điện $I$ gồm các điện tích $e$ đi qua một cách độc lập. Trong thời gian $\tau$, trung bình có $N = I\tau/e$ điện tích đi qua, với phương sai $N$. Dòng điện lấy trung bình trên $\tau$ là $I_\tau = Ne/\tau$. Phương sai của nó là
$$ \overline{(\Delta I_\tau)^2} = \frac{e^2 N}{\tau^2} = \frac{eI}{\tau} . $$
Phép lấy trung bình trên thời gian $\tau$ là một bộ lọc. Hệ số khuếch đại công suất của nó là $\left(\sin(\pi f\tau)/(\pi f\tau)\right)^2$, và @eq:nse-bandwidth cho băng thông nhiễu của nó là $1/(2\tau)$. Một nhiễu trắng $S_I$ đi qua nó có phương sai $S_I/(2\tau)$. Cho hai biểu thức bằng nhau,
$$ S_I = 2eI , \qquad i_\mathrm{rms} = \sqrt{2eI\,\Delta f} . $$ {#eq:nse-shot}
:::

::: definition def:nse-shot (Nhiễu bắn)
**Nhiễu bắn** của một dòng điện $I$ gồm các điện tích $e$ đi qua một hàng rào một cách độc lập là một nhiễu trắng có mật độ phổ $S_I = 2eI$.
:::

Bên cạnh chính dòng điện, nó lớn cỡ nào? Nhiễu tăng theo căn bậc hai của dòng điện, nên phần của nó trong dòng điện giảm đi. Trong một dải $\Delta f$, nhiễu tương đối là $\sqrt{2e\,\Delta f/I}$. Một dòng điện $\qty{1}{nA}$ trong $\qty{20}{kHz}$ mang 0,25 % nhiễu. Một dòng điện $\qty{1}{pA}$ mang 8 %.

::: example ex:nse-shot-microamp (Nhiễu bắn của dòng điện một điốt quang)
*Bài toán.* Một điốt quang được chiếu sáng cho dòng điện $\qty{1.0}{\mu A}$. Một bộ khuếch đại xuyên trở biến nó thành hiệu điện thế bằng một điện trở $R = \qty{1.0}{MΩ}$ (@sec:opa-transimpedance). Tìm nhiễu bắn của dòng điện trong một dải $\qty{20}{kHz}$, và so sánh nó với nhiễu Johnson của điện trở ở $\qty{20}{°C}$.

*Lời giải.* Theo @eq:nse-shot,
$$ \sqrt{S_I} = \sqrt{2 \times \qty{1.602e-19}{C} \times \qty{1.0e-6}{A}} = \qty{0.566}{pA/Hz^{1/2}} , $$
và trong $\qty{20}{kHz}$ nó cho $\qty{0.566}{pA/Hz^{1/2}} \times 141 = \qty{80}{pA}$ hiệu dụng. Điện trở đưa nó ra thành $\qty{80}{\mu V}$. Dòng nhiễu của điện trở là $\sqrt{4k_\mathrm{B}T/R} = \qty{0.127}{pA/Hz^{1/2}}$, cho $\qty{18}{\mu V}$ ở đầu ra. Nhiễu bắn gấp 4,4 lần nhiễu của điện trở, tính theo giá trị hiệu dụng.

*Kiểm tra.* Tỉ số của các bình phương trung bình là $2eIR/(4k_\mathrm{B}T) = 19{,}8$, và $\sqrt{19{,}8} = 4{,}4$. Đầu ra có $\qty{1.0}{V}$ tín hiệu với tổng cộng $\qty{82}{\mu V}$ nhiễu, một tỉ số tín hiệu trên nhiễu $82$ dB.
:::

## Nhiễu bắn so với nhiễu Johnson

::: figure fig:nse-shot {fig=e2-07-shot width=1}
Mật độ phổ của dòng nhiễu theo dòng điện, trên thang logarit. Nhiễu bắn $\sqrt{2eI}$ đi lên với độ dốc một nửa. Nhiễu Johnson của một điện trở $\qty{1}{MΩ}$ ở $\qty{20}{°C}$ là một nền phẳng ở $\qty{0.127}{pA/Hz^{1/2}}$. Chúng cắt nhau tại $I = 2k_\mathrm{B}T/(eR) = \qty{50.5}{nA}$, nơi hiệu điện thế trên điện trở là $2k_\mathrm{B}T/e = \qty{50.5}{mV}$.
:::

@fig:nse-shot vẽ hai nhiễu của ví dụ theo dòng điện. Dưới $\qty{50}{nA}$, điện trở quyết định nhiễu. Trên mức đó, dòng điện quyết định. Chỗ cắt nhau có một dạng gọn. Hai bình phương trung bình bằng nhau khi $2eI = 4k_\mathrm{B}T/R$, tức là khi hiệu điện thế $IR$ trên điện trở bằng $2k_\mathrm{B}T/e$, khoảng $\qty{50}{mV}$ ở nhiệt độ phòng. Một điện trở lớn hơn đạt tới nhiễu bắn ở một dòng điện nhỏ hơn.

Bài thực hành của chương này dùng đúng điều đó. Chiếu sáng một điốt quang mỗi lúc một mạnh hơn, và dòng nhiễu tăng theo $\sqrt{I}$. Độ dốc của bình phương trung bình theo dòng điện là $2e$, nên nó cho điện tích của một electron.

## Vì sao nó cho thấy điện tích đến theo từng cục

Hãy nhìn lại @eq:nse-shot. Nhiễu tỉ lệ với điện tích $e$ của mỗi hạt tải điện. Nếu điện tích chảy như một chất lưu liên tục, không có phần nhỏ nhất, thì $e$ sẽ bằng không và nhiễu cũng vậy. Một dòng điện cùng độ lớn gồm các điện tích lớn gấp đôi sẽ có bình phương trung bình của nhiễu lớn gấp đôi. Vậy nhiễu bắn của một dòng điện đều đếm được kích thước của những cục tạo nên nó, mà không cần nhìn thấy một cục nào.

## Nhiễu bắn xuất hiện ở đâu

Nhiễu bắn cần những điện tích đi qua một hàng rào từng hạt một, một cách ngẫu nhiên. Một điốt quang, một điốt phân cực thuận và cực gốc của một tranzito lưỡng cực có một hàng rào như thế: lớp chuyển tiếp của @sec:dio-shockley. Một đèn điện tử cũng có một hàng rào, khoảng hở giữa catốt và anốt của nó.

Dòng điện trong một dây kim loại hay một điện trở thì khác. Các electron ở đó đẩy nhau, và những lần đi qua của chúng không độc lập. Một điện trở có dòng điện chạy qua cho thấy nhiễu Johnson của nó, và hầu như không có nhiễu bắn. Vậy quy tắc của mục này thuộc về các lớp chuyển tiếp, đèn điện tử và ánh sáng, không phải về mọi dòng điện.

::: check chk:nse-shot
1. Tìm nhiễu bắn của một dòng điện $\qty{10}{nA}$ trong một dải $\qty{1}{kHz}$, và phần của nó trong dòng điện.
2. Dòng điện của một điốt quang chạy qua $\qty{100}{kΩ}$ ở nhiệt độ phòng. Trên dòng điện nào thì nhiễu bắn của nó vượt quá nhiễu Johnson của điện trở?
3. Một dòng điện gồm các điện tích $2e$ đi qua một hàng rào một cách độc lập, như các cặp electron đi vào một chất siêu dẫn từ một kim loại. Với cùng dòng điện, nhiễu bắn của nó thay đổi bao nhiêu lần?
:::
