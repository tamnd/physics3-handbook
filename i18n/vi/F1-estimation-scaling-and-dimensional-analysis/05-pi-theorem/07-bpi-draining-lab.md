---
title: "Thực hành: tháo nước khỏi chai"
source: content/F1-estimation-scaling-and-dimensional-analysis/05-pi-theorem/07-bpi-draining-lab.md
source_hash: "22e3317a"
translator: agent:f1
reviewed_by: ""
---

Nước chảy ra khỏi một cái chai qua một lỗ nhỏ trên nắp của nó. Mực nước hạ từ độ cao $h_1$ xuống độ cao $h_2$ phía trên lỗ trong thời gian $t_\text{d}$. Thời gian này phụ thuộc vào đường kính $d$ của lỗ, đường kính trong $D$ của chai, hai độ cao và $g$. Khối lượng riêng của nước là đại lượng duy nhất có $\mathsf{M}$, nên nó bị loại ra. Danh sách $t_\text{d}$, $d$, $D$, $h_1$, $h_2$, $g$ có $n = 6$ và hạng 2, nên nó có bốn nhóm:
$$ t_\text{d}\sqrt{\frac{g}{h_1}} = f\left( \frac{d}{D}, \frac{h_2}{h_1}, \frac{d}{h_1} \right) . $$ {#eq:bpi-drain-groups}
Độ nhớt và sức căng bề mặt của nước không có trong danh sách. Vì vậy định luật đúng khi tia nước chảy nhanh và lỗ không nhỏ đến mức nước nhỏ giọt.

## Số mũ từ Torricelli

Các nhóm để tự do một hàm của ba nhóm, nên chúng không thể cho số mũ của $d$. Thêm một điều vật lí sẽ cho nó. Nước rời khỏi lỗ với tốc độ rơi tự do từ độ cao của mực nước, $\sqrt{2gh}$, định luật Torricelli. Tốc độ này không phụ thuộc vào $d$. Vì vậy thể tích rời khỏi chai mỗi giây tỉ lệ với diện tích của lỗ, và thời gian tỉ lệ với diện tích của chai chia cho diện tích của lỗ. Với thừa số $c$ cho tia nước,
$$ t_\text{d} = \frac{1}{c}\left( \frac{D}{d} \right)^{2} \sqrt{\frac{2}{g}}\left( \sqrt{h_1} - \sqrt{h_2} \right) . $$ {#eq:bpi-drain}
Nó có dạng của @eq:bpi-drain-groups, với $d/h_1$ biến mất và $(D/d)^{2}$ thay cho hàm của $d/D$. Định luật đúng khi lỗ nhỏ so với chai, $d \ll D$, để mực nước hạ chậm. Tia nước hẹp lại ngay sau khi rời lỗ, nên dòng chảy có diện tích nhỏ hơn lỗ, và $c$ nhỏ hơn 1. Trên các trục log-log, thời gian theo $d$ là một đường thẳng có độ dốc $-2$.

::: example ex:bpi-half-hole (Một lỗ có kích thước bằng một nửa)
Một cái chai tháo hết nước từ vạch này đến vạch kia trong 21,1 s qua một lỗ 6,0 mm. Dự đoán thời gian qua một lỗ 3,0 mm trên cùng cái chai.

*Định luật.* Theo @eq:bpi-drain, $t_\text{d}$ tỉ lệ với $d^{-2}$ khi mọi thứ khác giữ nguyên.

*Thời gian.* $21.1\ \mathrm{s} \times (6.0/3.0)^{2} = 84.4$ s.

*Kiểm tra.* Lỗ có diện tích nhỏ hơn 4 lần, nên mỗi giây lượng nước chảy ra ít hơn 4 lần ở cùng một mực nước. Thời gian dài hơn 4 lần.
:::

::: lab lab:bpi-draining-bottles (Tháo nước khỏi chai) {kind=home kit=phone}
*Mục tiêu.* Đo thời gian tháo nước của một cái chai qua các lỗ có bốn đường kính, tìm số mũ của $d$ từ một phép khớp log-log, và so sánh nó với $-2$.

*Dụng cụ.* Một chai nhựa 1,5 L có thành thẳng. Bốn cái nắp vừa với chai. Một máy khoan tay với các mũi khoan 3, 4, 5 và 6 mm. Một bút đánh dấu, một cây thước và một dải giấy. Một cái chậu hoặc một bồn rửa. Nước. Một điện thoại có đồng hồ bấm giờ.

*Các bước.*

1. Một người lớn khoan một lỗ ở giữa mỗi nắp, với một mũi khoan khác nhau cho mỗi nắp. Lấy đường kính của mũi khoan làm $d$.
2. Một người lớn cắt bỏ đáy chai. Quấn một dải giấy quanh phần thẳng, đánh dấu chiều dài của nó, và chia cho $\pi$ để tìm $D$.
3. Vặn một nắp vào chai và cầm chai lộn ngược, nắp ở dưới (@fig:bpi-lab-setup). Đánh dấu các độ cao $h_1 = 200$ mm và $h_2 = 100$ mm phía trên lỗ trên phần thẳng.
4. Bịt lỗ bằng một ngón tay và đổ nước vào chai cao hơn vạch trên. Cầm chai phía trên chậu, và bỏ ngón tay ra.
5. Bấm đồng hồ khi mực nước đi qua vạch trên, và dừng đồng hồ ở vạch dưới. Làm như vậy ba lần, và lấy giá trị trung bình.
6. Làm các bước 3 đến 5 với mỗi nắp. Vẽ $\log t_\text{d}$ theo $\log d$, khớp một đường thẳng, và tìm độ dốc của nó.

::: safety
Mép cắt của chai và mép của các lỗ sắc. Một người lớn làm việc cắt và khoan, với nắp được kẹp trong một cái ê tô hoặc đặt trên một khối gỗ, không cầm trên tay. Dán băng dính che mép cắt. Lau sạch nước bị đổ, để không ai bị trượt ngã.
:::
:::

::: figure fig:bpi-lab-setup {fig=f1-05-lab-setup width=0.8}
Cái chai của @lab:bpi-draining-bottles, lộn ngược và bị cắt đáy. Lỗ có đường kính $d$ nằm trên nắp. Đồng hồ bấm giờ chạy trong khi mực nước hạ từ vạch ở $h_1$ xuống vạch ở $h_2$.
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là mô phỏng, không phải đo thật. Hãy dùng số đọc của chính bạn. Cái chai có $D = 88$ mm.

| $d$ (mm) | $t_\text{d}$, ba lần đo (s) | $t_\text{d}$ trung bình (s) |
| --- | --- | --- |
| 3,0 | 80,9; 79,6; 81,8 | 80,8 |
| 4,0 | 47,9; 48,6; 47,3 | 47,9 |
| 5,0 | 29,4; 28,9; 29,8 | 29,4 |
| 6,0 | 21,3; 20,8; 21,1 | 21,1 |

Phép khớp một đường thẳng bằng bình phương tối thiểu với bốn điểm của $\log t_\text{d}$ theo $\log d$ cho độ dốc $-1.96 \pm 0.05$ (@fig:bpi-lab-loglog). Độ bất định đến từ độ phân tán của các điểm quanh đường thẳng. Độ dốc khác $-2$ một lượng 0,8 độ bất định chuẩn, nên dữ liệu phù hợp với @eq:bpi-drain.

::: figure fig:bpi-lab-loglog {fig=f1-05-lab-loglog width=0.8 interactive=bpi-drain}
Các thời gian tháo nước trung bình của @lab:bpi-draining-bottles theo đường kính của lỗ, trên các trục log-log, với đường thẳng của phép khớp. Các số đọc là mô phỏng. Đường nét đứt có độ dốc $-2$ của @eq:bpi-drain.
:::

*Thừa số của tia nước.* Với mỗi lỗ, chia thời gian của @eq:bpi-drain với $c = 1$ cho thời gian đo được. Bốn giá trị cho giá trị trung bình $c = 0.61$. Tia nước có diện tích khoảng 0,61 diện tích của lỗ.

*Bài thực hành cho thấy gì.* Các nhóm cho dạng của định luật nhưng để tự do một hàm. Một điều vật lí, tốc độ Torricelli, xác định hàm của $d/D$, và bốn lỗ xác nhận số mũ trong phạm vi 3 %.
