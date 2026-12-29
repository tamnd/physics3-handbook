---
title: Hai họ hạt
source: content/Q2-quantum-mechanics/10-identical-particles/02-idp-two-signs.md
source_hash: "311c2474"
translator: agent
reviewed_by: ""
---

Một hạt ở trạng thái $a$ và một hạt khác cùng loại ở trạng thái $b$. Trạng thái của cả cặp là gì? Tích $a(x_1)\,b(x_2)$ không dùng được, vì nó nói ra ai là ai. Ta cần một hàm chứa cả hai trạng thái mà vẫn giữ được bí mật.

## Cả hai tích cùng một lúc

Có một tích thứ hai, $b(x_1)\,a(x_2)$. Nó kể cùng câu chuyện ấy với hai cái tên đổi cho nhau. Mỗi tích trong hai tích đều bị cấm, nhưng một tổng của chúng thì có thể có dấu:
$$ \psi_\pm(x_1, x_2) = \frac{a(x_1)\,b(x_2) \pm b(x_1)\,a(x_2)}{\sqrt2} . $$ {#eq:idp-pair}
Hãy hoán đổi $x_1$ và $x_2$ trong đó. Hai số hạng đổi chỗ cho nhau. Với dấu cộng, không có gì xảy ra, còn với dấu trừ, cả hàm đã đổi dấu. Vậy $\psi_+$ là đối xứng và $\psi_-$ là phản đối xứng. Số $\sqrt2$ làm cho xác suất toàn phần bằng 1 nếu $a$ và $b$ trực giao, và hai trạng thái của cùng một cái hộp thì trực giao.

Hai trạng thái này trông như thế nào? Hãy bình phương hàm. Với $a$ và $b$ là số thực, mật độ là
$$ |\psi_\pm|^2 = \tfrac12\,a(x_1)^2\,b(x_2)^2 + \tfrac12\,b(x_1)^2\,a(x_2)^2 \pm a(x_1)\,b(x_1)\,a(x_2)\,b(x_2) . $$ {#eq:idp-density}
Hai số hạng đầu là điều bạn chờ đợi ở hai hạt có tên, khi bạn không biết hạt nào ở trạng thái $a$. Số hạng cuối thì mới. Nó là một số hạng chéo, giống như số hạng ở phía sau hai khe (@eq:wfn-cross-term). Ở đó, một hạt có hai con đường. Ở đây, một cặp có hai cách để mô tả, và cả hai biên độ đều được tính.

::: figure fig:idp-densities {fig=q2-10-densities width=1 interactive=idp-plane}
Mật độ trên mặt phẳng của hai vị trí, khi một hạt ở trạng thái thấp nhất của hộp và một hạt ở trạng thái kế tiếp. Chỗ đậm hơn là chỗ có xác suất lớn hơn. (a) Hai hạt khác loại. Hình không trùng với ảnh gương của chính nó. (b) Hai hạt đồng nhất với dấu cộng. (c) Cũng vậy, với dấu trừ. Trong hình động, bạn chọn các trạng thái và dấu.
:::

Hãy nhìn đường gương trong @fig:idp-densities, nơi hai hạt ở cùng một vị trí. Đặt $x_1 = x_2 = x$ vào @eq:idp-pair. Với dấu cộng, bạn được $\sqrt2\,a(x)\,b(x)$, và mật độ là $2\,a(x)^2\,b(x)^2$. Nó gấp đôi mật độ của hai hạt khác loại. Với dấu trừ, hai tích triệt tiêu nhau, và mật độ bằng không hoàn toàn. Vậy một dấu đưa hai hạt lại gần nhau, còn dấu kia giữ chúng xa nhau.

::: example ex:idp-same-half (Cả hai trong cùng một nửa)
Một hạt ở trạng thái $\psi_1$ của hộp và một hạt ở $\psi_2$. Xác suất để tìm thấy cả hai trong nửa bên trái là bao nhiêu? Hãy so sánh hai hạt khác loại với hai trường hợp có dấu.

*Hai hạt khác loại.* Mỗi trạng thái có đối xứng gương của hộp, nên mỗi hạt ở nửa bên trái với xác suất $\frac12$. Cho cả hai, ta được $\frac12 \times \frac12 = \frac14$.

*Hai hạt đồng nhất.* Lấy tích phân @eq:idp-density trên nửa bên trái theo $x_1$ và theo $x_2$. Hai số hạng đầu lại cho $\frac18 + \frac18 = \frac14$. Số hạng chéo cho bình phương của
$$ \int_0^{L/2}\psi_1(x)\,\psi_2(x)\,\mathrm{d}x = \frac{2}{L}\int_0^{L/2}\sin\frac{\pi x}{L}\,\sin\frac{2\pi x}{L}\,\mathrm{d}x = \frac{4}{3\pi} = 0.424 . $$
Bình phương ấy là 0,180. Vậy xác suất là $0{,}250 + 0{,}180 = 0{,}430$ với dấu cộng, và $0{,}250 - 0{,}180 = 0{,}070$ với dấu trừ.

*Đọc kết quả.* Nửa bên phải cho kết quả y như vậy. Trong 100 lần, hai hạt khác loại ở cùng một nửa 50 lần. Với dấu cộng là 86 lần, và với dấu trừ là 14 lần. Các trạng thái và năng lượng thì như nhau trong cả ba trường hợp.
:::

## Boson và fermion

Tự nhiên dùng cả hai dấu. Các hạt có dấu cộng được gọi là **boson**, theo tên Satyendra Nath Bose. Các hạt có dấu trừ được gọi là **fermion**, theo tên Enrico Fermi. Một hạt thuộc họ nào thì có thể đọc ra từ spin của nó:

- Các hạt có spin $\frac12$, $\frac32$, $\frac52$ và cứ thế tiếp tục là fermion. Electron, proton và neutron có spin $\frac12$.
- Các hạt có spin 0, 1, 2 và cứ thế tiếp tục là boson. Photon có spin 1.

Chưa ai tìm ra một ngoại lệ nào. Trong sách này, quy tắc ấy là một sự thật mà ta nhận từ tự nhiên. Năm 1940, Wolfgang Pauli đã suy ra nó từ thuyết tương đối và lí thuyết trường [@pauli1940]. Chứng minh ấy dài, và chưa ai tìm được một chứng minh ngắn. Richard Feynman nói với sinh viên của ông rằng có lẽ điều này nghĩa là ta chưa hiểu trọn vẹn nguyên lí [@feynman1965]. Ít nhất thì bạn đã thấy một gợi ý. Spin $\frac12$ nhận một dấu trừ khi nó quay $360°$ (@sec:spn-full-turn). Hãy lấy một chiếc thắt lưng và đổi chỗ hai đầu của nó mà không quay chúng. Khi đó thắt lưng có đúng một vòng xoắn. Vậy một lần hoán đổi và một vòng quay trọn vẹn có liên quan với nhau.

## Nguyên tử đếm các phần của mình

Một nguyên tử heli gồm sáu hạt hoặc năm hạt. Nó là boson hay fermion? Hãy hoán đổi hai nguyên tử như thế. Bạn hoán đổi mọi electron của nguyên tử này với mọi electron của nguyên tử kia, và cả các proton lẫn neutron. Mỗi electron mang đến một thừa số $-1$, mỗi proton cũng vậy, và mỗi neutron cũng vậy. Dấu của nguyên tử là tích của tất cả các thừa số ấy. Nếu số hạt thành phần là chẵn, nguyên tử là boson. Nếu số ấy lẻ, nguyên tử là fermion.

Nguyên tử trung hoà có số electron bằng số proton. Cộng lại, chúng là một số chẵn. Vậy chỉ các neutron quyết định.

| Nguyên tử | Electron | Proton | Neutron | Tổng | Họ |
| --- | --- | --- | --- | --- | --- |
| hiđrô, $^1\mathrm{H}$ | 1 | 1 | 0 | 2 | boson |
| đơteri, $^2\mathrm{H}$ | 1 | 1 | 1 | 3 | fermion |
| heli 3, $^3\mathrm{He}$ | 2 | 2 | 1 | 5 | fermion |
| heli 4, $^4\mathrm{He}$ | 2 | 2 | 2 | 6 | boson |
| kali 40, $^{40}\mathrm{K}$ | 19 | 19 | 21 | 59 | fermion |
| rubiđi 87, $^{87}\mathrm{Rb}$ | 37 | 37 | 50 | 124 | boson |

: Nguyên tử là boson hay fermion, và số neutron của nó quyết định. {#tbl:idp-atoms}

Nguyên tử có bận tâm đến chuyện này không? Hai loại heli trả lời ngay. Về hoá học, chúng là hai anh em sinh đôi, và thêm hay bớt một neutron không làm thay đổi liên kết nào. Nhưng hãy làm lạnh chúng. Heli 4 lỏng bắt đầu chảy mà không có chút ma sát nào ở $\qty{2.17}{K}$. Ở đó, heli 3 lỏng không làm gì như thế. Bạn phải làm lạnh nó đến khoảng $\qty{2.5}{mK}$ dưới áp suất, gần bằng một phần nghìn nhiệt độ ấy, thì nó mới tìm được một cách khác để làm điều ấy. Tập T2 kể cả hai câu chuyện.

Cách đếm này có một giới hạn. Nguyên tử chỉ xử sự như một boson hay một fermion chừng nào nó còn nguyên vẹn. Nếu hai nguyên tử lại gần nhau đến mức các electron của chúng trộn lẫn, bạn phải quay lại đếm từng electron.

## Ít trạng thái hơn bạn tưởng

Một cặp có bao nhiêu trạng thái, nếu mỗi hạt có thể ở hai trạng thái $a$ và $b$? Hai đồng xu có bốn trường hợp. Ở đây tên của đồng xu có ý nghĩa: sấp và ngửa là một trường hợp, ngửa và sấp là một trường hợp khác. Với các hạt không có tên, hai trường hợp này không phải là hai, @fig:idp-two-lists.

::: figure fig:idp-two-lists {fig=q2-10-two-lists width=1}
Hai hạt và hai trạng thái, $a$ và $b$. Mỗi ô là một trạng thái của cặp. (a) Hai hạt khác loại có bốn. (b) Hai boson có ba. (c) Hai fermion có một.
:::

Boson có ba trạng thái: cả hai ở $a$, cả hai ở $b$, và $\psi_+$. Fermion chỉ có $\psi_-$. Cả hai ở $a$ sẽ là $a(x_1)\,a(x_2)$, và hàm này có dấu sai.

Chỉ riêng cách đếm đã đưa các boson lại với nhau. Giả sử mọi trạng thái của cặp có xác suất bằng nhau, như trong vật chất ấm mà khoảng cách giữa các mức nhỏ. Hai đồng xu giống nhau ở 2 trong 4 trường hợp. Hai boson ở cùng trạng thái trong 2 trên 3 trường hợp. Hai fermion không bao giờ ở cùng trạng thái. Chưa hề nhắc đến lực nào.

Đây không chỉ là một trò chơi với các con số. Năm 1924, Bose thấy rằng phải đếm ánh sáng trong một cái lò nóng theo cách này. Nếu photon có tên, công thức Planck không ra được (@eq:bbr-planck-nu). Không có tên thì ra.

::: check chk:idp-two-signs
1. Một hạt ở trạng thái $\psi_1$ của hộp và một hạt ở $\psi_3$. Cặp có dấu trừ. Mật độ tại $x_1 = x_2 = \frac12L$ là bao nhiêu? Còn với dấu cộng thì sao?
2. Liti có $Z = 3$. Nguyên tử có 3 hoặc 4 neutron. Loại nào trong hai loại là boson?
3. Hai hạt có chung ba trạng thái. Cặp có bao nhiêu trạng thái nếu chúng là hai hạt khác loại, hai boson, hai fermion?
:::
