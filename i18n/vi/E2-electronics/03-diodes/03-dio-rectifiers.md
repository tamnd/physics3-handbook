---
title: Mạch chỉnh lưu
source: content/E2-electronics/03-diodes/03-dio-rectifiers.md
source_hash: "a84e68ed"
translator: agent
reviewed_by: ""
---

Giờ ta đã có một cái van cho dòng điện. Liệu cái van ấy có biến được hàm sin thành một hiệu điện thế ổn định không? Chưa thể ngay được. Điốt đặt trên đường đi của hàm sin cho qua các nửa chu kì mang một dấu và chặn các nửa chu kì kia. Cái đi ra chỉ có một dấu nhưng còn xa mới ổn định. **Mạch chỉnh lưu** là mạch gồm các điốt, biến hiệu điện thế xoay chiều thành hiệu điện thế chỉ có một dấu; sau đó một tụ điện lấp các chỗ trống. Mục này dựng ba mạch chỉnh lưu thông dụng, thêm tụ điện vào, và tìm phần gợn sóng còn lại. Trên đường đi, ta sẽ gặp một điều mà bức tranh đơn giản che khuất: các điốt dẫn dòng điện thành những xung ngắn và mạnh.

Các ví dụ dùng một biến áp nhỏ cho $\qty{9.0}{V}$ hiệu dụng từ điện lưới, như ở E1. Đầu ra của nó là hàm sin biên độ $V_\mathrm{p} = \sqrt{2} \times \qty{9.0}{V} = \qty{12.7}{V}$, tần số $\qty{50}{Hz}$. Các điốt ở đây là điốt chỉnh lưu, lớn hơn 1N4148. Ta gán cho mỗi điốt một sụt áp cố định $V_\mathrm{F} = \qty{1.0}{V}$, một giá trị tròn cho các dòng điện lớn trong mạch chỉnh lưu. Biến áp nối vào điện lưới không phải thứ để thí nghiệm ở nhà, nên bài thực hành của chương này chỉ làm mạch chỉnh lưu ở vài vôn.

## Chỉnh lưu nửa chu kì

::: figure fig:dio-half-wave {fig=e2-03-half-wave width=1}
Mạch chỉnh lưu nửa chu kì. (a) Nguồn hình sin biên độ $V_\mathrm{p}$, tức cuộn thứ cấp của biến áp, mắc nối tiếp với một điốt và điện trở tải $R_\mathrm{L}$. (b) Hiệu điện thế của nguồn, nét mảnh, và hiệu điện thế trên tải, nét đậm, trong $\qty{40}{ms}$, với sụt áp cố định $\qty{1.0}{V}$. Tải nhận các nửa chu kì dương, thấp hơn một lượng $V_\mathrm{F}$, và không nhận được gì trong các nửa chu kì âm.
:::

Mạch chỉnh lưu đơn giản nhất là một điốt mắc nối tiếp với tải (@fig:dio-half-wave (a)). Khi nguồn dương hơn $V_\mathrm{F}$, điốt dẫn, và tải nhận hiệu điện thế nguồn trừ đi sụt áp. Khi nguồn âm, điốt chặn, và tải không nhận được gì (@fig:dio-half-wave (b)). Hiệu điện thế ra chỉ có một dấu và có giá trị trung bình khác không. Đồng hồ ở thang điện áp một chiều đọc giá trị trung bình ấy; với điốt lí tưởng, nó bằng $V_\mathrm{p}/\pi$. Ở đây ta được khoảng $\qty{4}{V}$ từ nguồn $\qty{9.0}{V}$ hiệu dụng.

*Mạch chỉnh lưu nửa chu kì* bỏ đi một nửa mỗi chu kì, và phần giữ lại đến thành từng bướu, năm mươi lần mỗi giây. Điốt của nó còn phải chịu toàn bộ điện áp ngược. Trong mỗi nửa chu kì âm, cả hiệu điện thế nguồn $V_\mathrm{p}$ đặt ngược lên điốt. Khi có tụ điện mắc song song với tải, như ở phần dưới, con số này lên gần $2V_\mathrm{p}$. Bảng thông số cho điện áp ngược cực đại, với 1N4148 là $\qty{75}{V}$, và điốt chỉnh lưu cần một khoảng dự phòng trên giá trị đỉnh.

## Chỉnh lưu hai nửa chu kì và mạch cầu

Muốn dùng cả hai nửa chu kì, ta phải lật nửa âm lên. *Mạch chỉnh lưu cầu* làm việc đó bằng bốn điốt (@fig:dio-bridge). Trong nửa chu kì dương, dòng điện rời đầu trên của nguồn, qua một điốt tới đầu trên của tải. Nó đi xuống qua tải rồi trở về qua điốt thứ hai. Trong nửa chu kì âm, hai điốt kia dẫn, và dòng điện qua tải theo đúng chiều như trước. Vậy tải nhận $\lvert v\rvert$, độ lớn hiệu điện thế nguồn, trừ đi hai sụt áp, vì trong mỗi nửa chu kì dòng điện đi qua hai điốt.

::: figure fig:dio-bridge {fig=e2-03-bridge width=1}
Mạch chỉnh lưu cầu: bốn điốt, nguồn $v$ và tải $R_\mathrm{L}$. (a) Khi đầu trên của nguồn dương, hai điốt dẫn, vẽ đậm, và dòng điện chạy xuống qua tải. (b) Khi đầu dưới dương, hai điốt kia dẫn, và dòng điện vẫn chạy xuống qua tải. Trong mỗi nửa chu kì, dòng điện đi qua hai điốt, còn hai điốt không dẫn thì mỗi chiếc chịu điện áp ngược $V_\mathrm{p}$.
:::

::: figure fig:dio-rectified {fig=e2-03-rectified width=1}
Hiệu điện thế ra của mạch chỉnh lưu cầu, không có tụ điện, trong $\qty{40}{ms}$. (a) Nguồn, biên độ $\qty{12.7}{V}$, tần số $\qty{50}{Hz}$. (b) Hiệu điện thế trên tải: bằng $\lvert v\rvert - 2V_\mathrm{F}$ khi độ lớn của nguồn trên $2V_\mathrm{F}$, và bằng không quanh mỗi lần nguồn đổi dấu. Cứ $\qty{10}{ms}$ có một bướu, với đỉnh $\qty{10.7}{V}$. Đường nét đứt là $\lvert v\rvert$.
:::

Hiệu điện thế ra của mạch cầu là một chuỗi bướu, giờ là một trăm bướu mỗi giây (@fig:dio-rectified). Giá trị trung bình của nó gần gấp đôi của mạch chỉnh lưu nửa chu kì. Khoảng trống giữa các bướu ngắn, chỉ nằm quanh các lần qua không. Một thiết kế cũ hơn, *mạch chỉnh lưu hai nửa chu kì* dùng biến áp có điểm giữa, đạt cùng kết quả chỉ với hai điốt. Biến áp của nó có một đầu ra ở chính giữa cuộn thứ cấp. Mỗi điốt phục vụ một nửa cuộn thứ cấp, và chỉ mất một sụt áp. Nhưng mỗi nửa cuộn dây chỉ làm việc một nửa thời gian. Ngày nay hầu hết các mạch chỉnh lưu là mạch cầu, và cầu bốn điốt được bán thành một linh kiện có bốn chân.

## Tụ lọc

Một chuỗi bướu vẫn chưa phải là hiệu điện thế ổn định. Hãy mắc một tụ điện lớn song song với tải. Gần mỗi đỉnh, các điốt dẫn và nạp tụ tới giá trị đỉnh. Sau đó nguồn giảm xuống, các điốt chặn, và chỉ còn tụ điện cấp điện cho tải đến tận đỉnh sau (@fig:dio-ripple (a)). Giữa hai đỉnh, tụ phóng điện một chút. Hiệu điện thế ra là một hiệu điện thế ổn định có hình răng cưa nhỏ chồng lên, gọi là **điện áp gợn sóng**, hay gọn hơn là gợn sóng.

::: figure fig:dio-ripple {fig=e2-03-ripple width=1}
Mạch chỉnh lưu cầu từ nguồn $\qty{9.0}{V}$ hiệu dụng, với $C = \qty{1000}{\mu F}$ và dòng tải không đổi $\qty{100}{mA}$, tính từng bước với sụt áp cố định $\qty{1.0}{V}$. (a) Hiệu điện thế trên tụ, nét đậm, phủ lên các bướu $\lvert v\rvert - 2V_\mathrm{F}$, nét mảnh: tụ được nạp tới $\qty{10.7}{V}$ ở mỗi đỉnh và giảm $\qty{0.88}{V}$ trước đỉnh sau. (b) Dòng điện qua các điốt: một xung dài khoảng $\qty{1.2}{ms}$ gần mỗi đỉnh, và bằng không giữa các xung. Với nguồn không có điện trở trong, xung đạt tới $\qty{1.6}{A}$.
:::

Gợn sóng lớn cỡ nào? Một ước lượng đơn giản là đủ để thiết kế.

::: derivation der:dio-ripple (Gợn sóng của mạch chỉnh lưu có tụ điện lớn) {lean="none: physics3-lean does not state the ripple of a rectifier yet; it is asked for"}
Coi dòng tải $I$ là không đổi, và tụ điện $C$ lớn đến mức gợn sóng nhỏ so với giá trị đỉnh. Khi đó các điốt chỉ dẫn trong thời gian ngắn quanh mỗi đỉnh. Tụ điện cấp điện cho tải gần như suốt khoảng thời gian $1/f_\mathrm{r}$ giữa hai đỉnh, với $f_\mathrm{r}$ là tần số của các đỉnh. Dòng điện không đổi $I$ chạy ra khỏi tụ làm hiệu điện thế trên tụ giảm với tốc độ $\mathrm{d}V/\mathrm{d}t = -I/C$. Trong thời gian $1/f_\mathrm{r}$, hiệu điện thế giảm một lượng
$$ \Delta V = \frac{I}{f_\mathrm{r}C} . $$ {#eq:dio-ripple}
Với mạch cầu hay mạch chỉnh lưu hai nửa chu kì, $f_\mathrm{r}$ gấp đôi tần số điện lưới: $\qty{100}{Hz}$ từ $\qty{50}{Hz}$. Với mạch chỉnh lưu nửa chu kì, $f_\mathrm{r}$ bằng tần số điện lưới, và gợn sóng lớn gấp đôi.
:::

Nếu tải là điện trở $R_\mathrm{L}$ thay vì một dòng điện không đổi, tụ điện phóng điện theo hàm mũ của E1, @eq:cur-rc-discharge. Khi hằng số thời gian $R_\mathrm{L}C$ dài so với $1/f_\mathrm{r}$, trong khoảng thời gian đó hàm mũ gần trùng với tiếp tuyến của nó. Khi ấy @eq:dio-ripple vẫn đúng, với $I = V_\mathrm{p}/R_\mathrm{L}$. $C$ càng lớn, ước lượng càng chính xác. Với tụ điện nhỏ, ước lượng sai, vì khi đó các điốt dẫn trong một phần lớn của mỗi chu kì.

::: example ex:dio-ripple (Mạch chỉnh lưu cho 100 mA)
*Bài toán.* Một mạch chỉnh lưu cầu mắc vào biến áp $\qty{9.0}{V}$ hiệu dụng, $\qty{50}{Hz}$, có tụ điện $\qty{1000}{\mu F}$ và cấp dòng không đổi $\qty{100}{mA}$. Tìm giá trị đỉnh của hiệu điện thế ra, gợn sóng và hiệu điện thế thấp nhất.

*Lời giải.* Giá trị đỉnh là $V_\mathrm{p} - 2V_\mathrm{F} = \qty{12.73}{V} - \qty{2.0}{V} = \qty{10.7}{V}$. Các đỉnh đến với tần số $f_\mathrm{r} = \qty{100}{Hz}$, nên theo @eq:dio-ripple
$$ \Delta V = \frac{\qty{0.100}{A}}{\qty{100}{Hz} \times \qty{1000e-6}{F}} = \qty{1.0}{V} , $$
và hiệu điện thế thấp nhất vào khoảng $\qty{10.7}{V} - \qty{1.0}{V} = \qty{9.7}{V}$.

*Kiểm tra.* Phép tính từng bước ở @fig:dio-ripple cho gợn sóng $\qty{0.88}{V}$. Ước lượng cao hơn 14 %, vì trong mỗi $\qty{10}{ms}$ tụ được nạp lại mất $\qty{1.2}{ms}$ và chỉ phóng điện trong $\qty{8.8}{ms}$. Ước lượng sai về phía an toàn. Điện dung gấp mười lần sẽ cho gợn sóng còn một phần mười, và tụ điện $\qty{10000}{\mu F}$ đã là một cái lon dài vài xentimét.
:::

Gợn sóng $\qty{1}{V}$ trên $\qty{10}{V}$ là quá nhiều với hầu hết các mạch. Người thiết kế có ba cách làm nó nhỏ đi: tụ điện lớn hơn, dòng điện nhỏ hơn, hoặc một bộ ổn áp đặt sau tụ. Bộ ổn áp giữ hiệu điện thế ra ổn định trong khi đầu vào của nó thay đổi. Bộ sạc điện thoại ở mục sau đi theo cách thứ tư.

## Các xung dòng điện

Hãy nhìn lại @fig:dio-ripple (b). Các điốt chỉ dẫn khi nguồn cao hơn hiệu điện thế trên tụ, trong khoảng $\qty{1.2}{ms}$ quanh mỗi đỉnh. Trong thời gian đó, chúng phải bù lại toàn bộ điện tích mà tải đã lấy trong $\qty{10}{ms}$, tức $\qty{0.100}{A} \times \qty{10}{ms} = \qty{1.0}{mC}$. Vậy dòng điện trung bình trong một xung vào khoảng $\qty{1.0}{mC}/\qty{1.2}{ms} = \qty{0.8}{A}$, gấp tám lần dòng tải, và giá trị đỉnh còn cao hơn nữa. Tụ điện càng lớn thì gợn sóng càng nhỏ, xung càng ngắn, và đỉnh xung càng cao.

Các xung này quan trọng theo ba cách. Các điốt phải chịu được dòng đỉnh, chứ không chỉ dòng trung bình. Biến áp phải tải được các xung ấy. Cùng một điện tích dồn vào xung ngắn hơn nghĩa là giá trị hiệu dụng của dòng điện lớn hơn, mà cuộn dây nóng lên theo bình phương dòng điện. Và chính điện lưới cũng nhận thấy các xung này. Dòng điện chạy thành những xung ngắn ở mỗi đỉnh thì khác xa hàm sin. Chương 2 cho biết điều đó nghĩa là gì: nó giàu hoạ âm ở $\qty{150}{Hz}$, $\qty{250}{Hz}$ và cao hơn. Một toà nhà lớn đầy mạch chỉnh lưu làm méo hiệu điện thế của chính lưới điện cấp cho nó. Vì lí do đó, bộ nguồn dùng điện lưới công suất trên $\qty{75}{W}$ bán ở châu Âu phải lấy dòng điện gần với hình sin.

::: check chk:dio-rectifiers
1. Một mạch chỉnh lưu nửa chu kì với điốt lí tưởng được cấp $\qty{6.0}{V}$ hiệu dụng. Tìm giá trị đỉnh của hiệu điện thế ra và giá trị trung bình mà đồng hồ ở thang điện áp một chiều chỉ.
2. Một mạch chỉnh lưu cầu có tụ điện cấp $\qty{50}{mA}$ từ nguồn $\qty{60}{Hz}$. Điện dung bằng bao nhiêu thì giữ được gợn sóng dưới $\qty{0.5}{V}$?
3. Vì sao với cùng tụ điện và tải, gợn sóng của mạch chỉnh lưu nửa chu kì lại gấp đôi của mạch cầu?
4. Một mạch cầu có tụ lọc cấp điện cho tải, và bạn tăng gấp đôi điện dung. Gợn sóng, độ dài các xung dòng điện và đỉnh của chúng thay đổi thế nào?
:::
