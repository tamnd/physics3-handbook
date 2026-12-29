---
title: Nhiễu Johnson
source: content/E2-electronics/07-noise/02-nse-johnson.md
source_hash: "ead3223a"
translator: agent
reviewed_by: ""
---

Mọi điện trở ở nhiệt độ trên không độ tuyệt đối đều tự tạo ra một hiệu điện thế nhiễu. Các electron của nó chuyển động hỗn loạn theo nhiệt, và ở mỗi lúc tình cờ có vài electron ở đầu này nhiều hơn ở đầu kia. Điều đó cho một hiệu điện thế nhỏ giữa hai đầu, đổi dấu nhiều triệu lần mỗi giây. Mục này cho độ lớn của nó, chỉ ra công thức đến từ đâu, và xem lại số liệu năm 1928 đã tìm ra nó.

## Phép đo của Johnson

Johnson lắp một bộ khuếch đại gồm sáu tầng đèn điện tử, đặt trong một tủ thép, với một bộ lọc cho qua một dải khoảng từ $\qty{500}{Hz}$ đến $\qty{1000}{Hz}$ [@johnson1928]. Một cặp nhiệt điện và một đồng hồ ở đầu ra đọc bình phương trung bình của hiệu điện thế ra. Riêng các đèn đã cho khoảng một phần mười số chỉ mà ông đo được với các điện trở, và ông trừ phần đó đi.

Rồi ông thử nhiều loại vật dẫn: màng mực, một sợi than, màng platin và màng đồng, một dây hợp kim đồng, và các ống đựng dung dịch muối. Ông đặt mỗi vật trong một bể nước sôi, nước đá đang tan, đá khô trong axeton hoặc không khí lỏng. Hai sự kiện hiện ra. Bình phương trung bình của hiệu điện thế tăng tỉ lệ với điện trở, và tỉ lệ với nhiệt độ tuyệt đối. Và vật liệu không tạo ra khác biệt nào: một ống nước muối cho cùng một nhiễu như một dây kim loại có cùng điện trở.

::: figure fig:nse-johnson-data {fig=e2-07-johnson-data width=1}
Hằng số Boltzmann từ 23 lần đo trong Bảng I của bài báo của Johnson [@johnson1928], mỗi lần tìm từ nhiễu của một điện trở gần $\qty{298}{K}$ và hệ số khuếch đại đo được của bộ khuếch đại. Đường liền là giá trị trung bình của chúng, $\qty{1.27e-23}{J/K}$, với độ lệch trung bình 13 %. Đường nét đứt là giá trị chính xác ngày nay, $\qty{1.380649e-23}{J/K}$.
:::

Từ độ dốc, Johnson tìm được một hằng số trùng với hằng số Boltzmann $k_\mathrm{B}$ của các định luật chất khí. @fig:nse-johnson-data cho thấy 23 giá trị của ông từ các lần đo ở nhiệt độ phòng. Chúng tản mát 13 % quanh giá trị trung bình $\qty{1.27e-23}{J/K}$, thấp hơn giá trị chính xác 8 %. Tiếng xì của một điện trở đo hằng số nối nhiệt độ với năng lượng, bằng một đồng hồ trên bàn thí nghiệm.

## Công thức

::: definition def:nse-johnson (Nhiễu Johnson)
**Nhiễu Johnson** của một điện trở $R$ ở nhiệt độ tuyệt đối $T$ là một nhiễu trắng có mật độ phổ
$$ S_V = 4k_\mathrm{B}TR , \qquad v_\mathrm{rms} = \sqrt{4k_\mathrm{B}TR\,\Delta f} $$ {#eq:nse-johnson}
trong một dải $\Delta f$. Nó cũng được gọi là nhiễu nhiệt, hay nhiễu Johnson-Nyquist.
:::

Các con số rất nhỏ. Ở $\qty{20}{°C}$, $4k_\mathrm{B}T = \qty{1.62e-20}{J}$. Một điện trở $\qty{1}{kΩ}$ cho $\qty{4.0}{nV/\sqrt{Hz}}$, và căn bậc hai tăng theo $\sqrt{R}$: $\qty{12.7}{nV/\sqrt{Hz}}$ với $\qty{10}{kΩ}$ và $\qty{127}{nV/\sqrt{Hz}}$ với $\qty{1}{MΩ}$. Trong dải của @fig:nse-opening, từ $\qty{20}{Hz}$ đến $\qty{20}{kHz}$, điện trở một mêgaôm cho $\qty{127}{nV/\sqrt{Hz}} \times \sqrt{\qty{19980}{Hz}} = \qty{18.0}{\mu V}$ hiệu dụng.

::: example ex:nse-ten-kilohm (Nhiễu của một điện trở trên bàn)
*Bài toán.* Tìm hiệu điện thế nhiễu hiệu dụng của một điện trở $\qty{10}{kΩ}$ ở $\qty{20}{°C}$ trong một dải $\qty{1}{Hz}$ và trong một dải $\qty{10}{kHz}$. Đây là câu trả lời cho @fig:nse-predict.

*Lời giải.* Với $T = \qty{293.15}{K}$,
$$ S_V = 4 \times \qty{1.380649e-23}{J/K} \times \qty{293.15}{K} \times \qty{10000}{Ω} = \qty{1.62e-16}{V^2/Hz} . $$
Căn bậc hai của nó là $\qty{12.7}{nV/\sqrt{Hz}}$, nên một dải $\qty{1}{Hz}$ chứa $\qty{12.7}{nV}$ hiệu dụng, lựa chọn thứ hai của @fig:nse-predict. Một dải $\qty{10}{kHz}$ chứa nhiều hơn $\sqrt{10\,000} = 100$ lần, tức $\qty{1.27}{\mu V}$.

*Kiểm tra.* Đơn vị: $\mathrm{J} = \mathrm{V\,A\,s}$ và $\mathrm{Ω} = \mathrm{V/A}$, nên $\mathrm{J\,Ω} = \mathrm{V^2\,s} = \mathrm{V^2/Hz}$. Dải tăng mười nghìn lần, nhưng giá trị hiệu dụng chỉ tăng một trăm lần, như với mọi nhiễu trắng.
:::

Làm lạnh có giúp nhiều không? Ít hơn bạn mong. Trong nước đá đang tan, ở $\qty{273}{K}$, cùng điện trở ấy cho $\qty{12.3}{nV/\sqrt{Hz}}$, chỉ nhỏ hơn 3,5 % về giá trị hiệu dụng. Trong nitơ lỏng, ở $\qty{77}{K}$, nó cho $\qty{6.5}{nV/\sqrt{Hz}}$, bằng một nửa giá trị ở nhiệt độ phòng. Bài thực hành của chương này dùng nước đá: một thay đổi 7 % của bình phương trung bình là nhỏ, nhưng đủ để cho thấy nhiễu đi theo nhiệt độ.

## Mô hình của một điện trở có nhiễu

Với một mạch, một điện trở có nhiễu là một điện trở không nhiễu có một nguồn nhiễu bên trong. Dạng Thévenin đặt một nguồn hiệu điện thế $\sqrt{4k_\mathrm{B}TR}$ mắc nối tiếp (@sec:ckt-thevenin). Dạng Norton đặt một nguồn dòng $\sqrt{4k_\mathrm{B}T/R}$ mắc song song (@sec:ckt-norton). Hai dạng cho cùng một nhiễu ở hai cực, vì nguồn dòng nhân với $R$ bằng nguồn hiệu điện thế.

::: figure fig:nse-johnson-model {fig=e2-07-johnson-model width=1}
(a) Một điện trở thật, có nhiễu. (b) Mô hình Thévenin: một điện trở $R$ không nhiễu mắc nối tiếp với một hiệu điện thế nhiễu có mật độ phổ $4k_\mathrm{B}TR$. (c) Mô hình Norton: một điện trở $R$ không nhiễu mắc song song với một dòng nhiễu có mật độ phổ $4k_\mathrm{B}T/R$. Với $\qty{10}{kΩ}$ ở $\qty{20}{°C}$, các nguồn là $\qty{12.7}{nV/\sqrt{Hz}}$ và $\qty{1.27}{pA/\sqrt{Hz}}$.
:::

Nên dùng dạng nào? Dạng dòng điện cho thấy một điều mà dạng hiệu điện thế che đi. Một điện trở lớn hơn có hiệu điện thế nhiễu lớn hơn nhưng dòng nhiễu nhỏ hơn. Một mạch đọc dòng điện, như bộ khuếch đại điốt quang ở @sec:opa-transimpedance, muốn điện trở của nó lớn, không phải nhỏ.

Hai điện trở mắc nối tiếp có các nguồn độc lập, nên bình phương trung bình của chúng cộng lại theo @eq:nse-quadrature: $4k_\mathrm{B}T(R_1 + R_2)$. Đó là nhiễu của một điện trở $R_1 + R_2$, đúng như phải thế. Hai điện trở mắc song song cho nhiễu của điện trở tương đương song song: hai điện trở $\qty{10}{kΩ}$ cho $\qty{9.0}{nV/\sqrt{Hz}}$, nhiễu của $\qty{5}{kΩ}$. Chỉ điện trở ở hai cực là đáng kể, không phải các phần tạo nên nó.

## Công thức đến từ đâu

Harry Nyquist, đồng nghiệp của Johnson ở Phòng thí nghiệm Bell, tìm ra công thức từ nhiệt động lực học [@nyquist1928]. Lập luận của ông gồm ba bước.

Thứ nhất, nối hai điện trở cùng giá trị $R$, ở cùng nhiệt độ. Nhiễu của mỗi điện trở đẩy một dòng điện qua điện trở kia và làm nó nóng lên. Nếu một điện trở cho công suất nhiễu lớn hơn điện trở kia, nhiệt sẽ truyền từ nó sang điện trở kia mà không có chênh lệch nhiệt độ. Định luật II của nhiệt động lực học cấm điều đó. Vậy công suất nhiễu mà một điện trở gửi vào một điện trở bằng nó chỉ phụ thuộc vào $R$ và $T$, không phụ thuộc vào vật liệu. Điều đó giải thích sự kiện thứ hai của Johnson.

Thứ hai, điều này phải đúng trong mỗi dải tần số. Nyquist đặt giữa hai điện trở một bộ lọc chỉ cho qua một dải, và lập luận vẫn đúng. Vậy phần của mỗi dải cũng cố định.

Thứ ba, ông tìm độ lớn của nó từ một đường dây dài nối hai điện trở, trong đó sóng chạy qua chạy lại. Mỗi cách mà đường dây có thể dao động chứa trung bình một năng lượng $k_\mathrm{B}T$, theo định lí phân bố đều năng lượng (Q1). Đếm các cách trong một dải $\Delta f$ cho một công suất $k_\mathrm{B}T\,\Delta f$ mà mỗi điện trở gửi vào điện trở kia.

::: figure fig:nse-nyquist {fig=e2-07-nyquist width=1}
Lập luận của Nyquist. (a) Hai điện trở cùng $R$ và cùng $T$ nối với nhau: mỗi điện trở gửi công suất $k_\mathrm{B}T\,\Delta f$ vào điện trở kia, và hai dòng năng lượng cân bằng. (b) Nguồn nhiễu $\sqrt{4k_\mathrm{B}TR\,\Delta f}$ của một điện trở đẩy dòng điện $v/(2R)$ qua cả hai, và đưa công suất $v^2/(4R)$ vào điện trở kia.
:::

Bước cuối là lí thuyết mạch. Trên @fig:nse-nyquist (b), hiệu điện thế nhiễu $v$ của điện trở bên trái đẩy một dòng điện $v/(2R)$ qua hai điện trở mắc nối tiếp. Công suất trên điện trở bên phải là $\overline{v^2}/(4R)$. Cho nó bằng $k_\mathrm{B}T\,\Delta f$ ta được $\overline{v^2} = 4k_\mathrm{B}TR\,\Delta f$, tức là @eq:nse-johnson.

Công suất $k_\mathrm{B}T\,\Delta f$ là công suất nhiễu lớn nhất mà một điện trở có thể cấp cho một tải. Nó không phụ thuộc vào $R$. Ở $\qty{290}{K}$, nó là $\qty{4.0e-21}{W}$ trên mỗi héc, hay $\qty{-174}{dBm}$ trên mỗi héc, mức sàn của mọi máy thu vô tuyến.

## Kiểm tra bằng một tụ điện

Có một con đường thứ hai tới cùng kết quả, và nó là một phép kiểm tra tốt. Mắc một tụ điện $C$ song song với một điện trở $R$, như trên @fig:nse-ktc. Hiệu điện thế trên tụ là nhiễu của điện trở, đã qua bộ lọc thông thấp RC.

::: figure fig:nse-ktc {fig=e2-07-ktc width=1}
(a) Một điện trở $R$ và một tụ điện $C$, không có linh kiện nào khác. (b) Căn bậc hai của mật độ phổ của hiệu điện thế trên $C = \qty{10}{nF}$ ở $\qty{20}{°C}$, với $R$ bằng 1, 10 và $\qty{100}{kΩ}$. Một $R$ lớn hơn nâng phần phẳng lên nhưng dời tần số gãy xuống. Mỗi đường cong chứa cùng một bình phương trung bình, $k_\mathrm{B}T/C$, nên mỗi đường cho $\qty{0.64}{\mu V}$ hiệu dụng.
:::

::: derivation der:nse-ktc (Nhiễu trên một tụ điện) {lean="none: physics3-lean does not state the noise of an RC circuit yet; it is asked for, with the noise bandwidth of one RC stage"}
Tụ điện chứa năng lượng trung bình $\tfrac12 C\overline{v^2}$. Ở trạng thái cân bằng tại nhiệt độ $T$, định lí phân bố đều năng lượng cho mỗi kho năng lượng như thế giá trị trung bình $\tfrac12 k_\mathrm{B}T$. Vậy
$$ \overline{v^2} = \frac{k_\mathrm{B}T}{C} . $$ {#eq:nse-ktc}
Từ phía mạch điện, nhiễu trắng $4k_\mathrm{B}TR$ đi qua một bộ lọc thông thấp có băng thông nhiễu $1/(4RC)$ của @eq:nse-rc-bandwidth. Bình phương trung bình là tích của chúng, $4k_\mathrm{B}TR/(4RC) = k_\mathrm{B}T/C$. Hai con đường khớp nhau, và $R$ biến mất.
:::

Vậy bình phương trung bình trên một tụ điện chỉ phụ thuộc vào $C$ và $T$. Với $\qty{10}{nF}$ ở nhiệt độ phòng, giá trị hiệu dụng là $\qty{0.64}{\mu V}$, và với $\qty{10}{pF}$ là $\qty{20}{\mu V}$. *Nhiễu kT/C* này quan trọng trong mọi mạch lấy mẫu một hiệu điện thế lên một tụ nhỏ rồi mở khóa. Một bộ chuyển đổi làm thế ở mỗi mẫu. Cách chữa là một tụ lớn hơn, hoặc lấy trung bình nhiều mẫu.

## Nơi công thức dừng lại

Công thức đúng cho một điện trở ở trạng thái cân bằng. Có ba giới hạn đáng biết.

Nhiễu chỉ trắng tới khoảng $k_\mathrm{B}T/h$, nơi các hiệu ứng lượng tử cắt nó đi. Ở nhiệt độ phòng, đó là $\qty{6}{THz}$, xa hơn mọi mạch ở đây.

Một tụ điện hay một cuộn cảm lí tưởng không tạo ra nhiễu Johnson, vì nó không biến năng lượng nào thành nhiệt. Chỉ phần điện trở của một trở kháng mới có nhiễu.

Một dòng điện chạy qua điện trở có thể thêm một nhiễu nữa, ngoài nhiễu Johnson. Điện trở than là tệ nhất; điện trở màng kim loại gần lí tưởng. Nhiễu thêm ấy thuộc loại $1/f$ ở @sec:nse-flicker. Bản thân nhiễu Johnson không cần dòng điện, và nó như nhau dù có hay không có dòng.

::: figure fig:nse-johnson {fig=e2-07-johnson width=1 interactive=nse-johnson}
Nhiễu Johnson của một điện trở $\qty{100}{kΩ}$ ở $\qty{20}{°C}$, mô phỏng. (a) Vết nhiễu trong một dải $\qty{20}{kHz}$: $\qty{5.7}{\mu V}$ hiệu dụng. (b) Mật độ phổ của nó: phẳng ở $\qty{40}{nV/\sqrt{Hz}}$ cho tới bờ của dải. Trong hình động, bạn đặt $R$, $T$ và dải tần, rồi xem vết nhiễu và phổ.
:::

@fig:nse-johnson ghép các phần lại với nhau. Một $R$ lớn hơn hay một điện trở nóng hơn nâng đường phẳng của phổ lên. Một dải rộng hơn cho nhiều nhiễu hơn đi qua, và vết nhiễu tăng theo căn bậc hai của dải.

::: check chk:nse-johnson
1. Tìm mật độ phổ nhiễu của $\qty{4.7}{kΩ}$ ở $\qty{20}{°C}$, và nhiễu hiệu dụng của nó trong một dải $\qty{20}{kHz}$.
2. Hai điện trở $\qty{100}{kΩ}$ mắc song song. Tìm mật độ phổ dòng nhiễu của chúng.
3. Một tụ lấy mẫu $\qty{1}{pF}$ được nạp qua một khóa, rồi khóa mở ra. Tìm hiệu điện thế nhiễu hiệu dụng của nó ở nhiệt độ phòng.
:::
