---
title: Các kết quả tương quan
source: content/F2-measurement-and-uncertainty/08-combining-measurements/04-cmb-correlated.md
source_hash: "38d43de6"
translator: agent
reviewed_by: ""
---

Hai con lắc treo cạnh nhau, một con dài 0,400 m và một con dài 2,000 m. Cả hai chiều dài được đọc bằng một thước dây có cái móc ở đầu số không bị cong. Không ai biết nó cong bao nhiêu, nhưng sai số như nhau trong cả hai số đọc. Giờ đây hai giá trị của $g$ có chung một sai số, và trung bình có trọng số của @eq:cmb-wmean không còn áp dụng được. Cái gì thay thế nó?

## Hai kết quả có hiệp phương sai

Kết hợp chúng như trước, $\bar{x} = a\,x_1 + (1 - a)\,x_2$, nhưng bây giờ giữ hiệp phương sai $u_{12} = u(x_1, x_2)$ trong định luật lan truyền:
$$ u^2(\bar{x}) = a^2 u_1^2 + (1 - a)^2 u_2^2 + 2a(1 - a)\,u_{12} , $$
trong đó $u_1 = u(x_1)$ và $u_2 = u(x_2)$. Cho hệ số góc bằng không, ta được trọng số tốt nhất và phương sai nhỏ nhất (@exr:cmb-corr-derive):
$$ a = \frac{u_2^2 - u_{12}}{u_1^2 + u_2^2 - 2u_{12}} , \qquad u^2(\bar{x}) = \frac{u_1^2 u_2^2 - u_{12}^2}{u_1^2 + u_2^2 - 2u_{12}} . $$ {#eq:cmb-corr-mean}
Với $u_{12} = 0$, đây là các trọng số $1/u^2$ và @eq:cmb-u-wmean.

Hãy nhìn tử số của $a$. Gọi $x_2$ là kết quả có độ bất định nhỏ hơn. Nếu $u_{12} > u_2^2$, tức là $r > u_2/u_1$, thì trọng số $a$ của kết quả kém hơn trở thành âm. Khi đó $\bar{x}$ nằm ngoài khoảng giữa hai giá trị, vượt qua giá trị tốt hơn. Điều này trông có vẻ sai, nhưng không phải vậy. Một sai số chung lớn đẩy cả hai giá trị về cùng một phía. Nếu nó đẩy kết quả kém hơn đi xa hơn, khoảng cách giữa hai giá trị cho thấy sai số chung lớn đến đâu. Khi đó trung bình sẽ hiệu chính cho sai số ấy.

Với $n$ kết quả có ma trận độ bất định $\mathsf{V}$ của Chương 7, quy tắc trở thành một công thức ma trận. Các trọng số là tổng theo hàng của $\mathsf{V}^{-1}$, chia cho tổng mọi phần tử của nó, và $u^2(\bar{x})$ bằng một chia cho tổng đó. @sec:cmb-big-g dùng công thức này cho các giá trị của $G$.

::: example ex:cmb-correlated (Hai con lắc và một cái móc cong)
Con lắc ngắn, $L_1 = \qty{0.400}{m}$, cho $g_1 = \qty{9.7905}{m/s^2}$, và con lắc dài, $L_2 = \qty{2.000}{m}$, cho $g_2 = \qty{9.8062}{m/s^2}$; cả hai đều là mô phỏng. Bảng tổng hợp của chúng khi chưa tính cái móc cho $\qty{0.0080}{m/s^2}$ và $\qty{0.0030}{m/s^2}$. Cái móc thêm cùng một sai số $\delta_0$ vào cả hai chiều dài, trong giới hạn $\pm\qty{1.5}{mm}$. Tìm trung bình có trọng số có tính hiệp phương sai, và so sánh nó với trung bình bỏ qua hiệp phương sai.

*Ước lượng.* Sai số 1 mm bằng 0,25 phần trăm chiều dài ngắn và 0,05 phần trăm chiều dài dài. Vậy cái móc làm $g_1$ dịch chuyển gấp năm lần $g_2$, và khoảng cách giữa chúng phần lớn là do cái móc. Trung bình sẽ nằm hơi vượt qua $g_2$, về phía xa $g_1$.

*Giải.* Coi như phân bố chữ nhật, $u(\delta_0) = 1{,}5/\sqrt{3}\ \mathrm{mm} = \qty{0.866025}{mm}$. Vì $g = 4\pi^2 L/T^2$, một thay đổi $\delta_0$ của $L$ làm $g$ thay đổi $(g/L)\,\delta_0$. Các phần chung là $(9{,}7905/0{,}400) \times 0{,}866025 \times 10^{-3} = \qty{0.0211971}{m/s^2}$ và $(9{,}8062/2{,}000) \times 0{,}866025 \times 10^{-3} = \qty{0.00424621}{m/s^2}$. Vậy
$$ u_1 = \sqrt{0.0211971^2 + 0.0080^2} = \qty{0.0226565}{m/s^2} , \qquad u_2 = \sqrt{0.00424621^2 + 0.0030^2} = \qty{0.00519907}{m/s^2} , $$
và $u_{12} = 0{,}0211971 \times 0{,}00424621 = 9{,}0007 \times 10^{-5}\ \mathrm{(m/s^2)^2}$, với $r = 0{,}764$. Giá trị này lớn hơn $u_2/u_1 = 0{,}229$, nên trung bình sẽ ra ngoài khoảng giữa hai giá trị. @eq:cmb-corr-mean cho
$$ a = \frac{2.703 - 9.001}{51.332 + 2.703 - 18.001} = -0.1748 , $$
với mọi số hạng tính theo đơn vị $10^{-5}\ \mathrm{(m/s^2)^2}$. Khi đó $\bar{g} = -0{,}1748 \times 9{,}7905 + 1{,}1748 \times 9{,}8062 = \qty{9.80894}{m/s^2}$ và $u(\bar{g}) = \qty{0.00400}{m/s^2}$.

*Kiểm tra.* Bỏ qua hiệp phương sai thì @eq:cmb-wmean cho $\qty{9.80541}{m/s^2}$ với độ bất định chuẩn $\qty{0.00507}{m/s^2}$, nằm giữa hai giá trị. Hai đáp án chênh nhau 0,0035 m/s², gần bằng một $u$.

*Ý nghĩa.* Con lắc ngắn đọc thấp hơn, nên nhiều khả năng cái móc làm cả hai chiều dài đọc ngắn đi. Con lắc dài chịu một phần năm ảnh hưởng đó, và trung bình bù lại phần ấy. @fig:cmb-correlated vẽ cả hai giá trị trung bình. Cách này chỉ đúng nếu mô hình của sai số chung là đúng: một độ lệch không đổi, như nhau ở cả hai chiều dài. Một hệ số tỉ lệ chung, làm mỗi $g$ thay đổi cùng một tỉ lệ, sẽ cho hiệp phương sai khác và trung bình khác.
:::

::: figure fig:cmb-correlated {fig=f2-08-correlated width=1 interactive=correlated-pair}
Hai giá trị tương quan của $g$, mô phỏng, từ một con lắc ngắn và một con lắc dài đọc bằng cùng một thước dây có móc cong. Mỗi giá trị có một thanh dài bằng một độ bất định chuẩn: 9,7905 với $u = 0{,}0227$ và 9,8062 với $u = 0{,}0052$, tính bằng m/s². Hình thoi tô đặc là trung bình có trọng số có tính hiệp phương sai, 9,8089 với $u = 0{,}0040$, nằm ngoài khoảng giữa hai giá trị. Hình thoi rỗng là trung bình bỏ qua hiệp phương sai, 9,8054 với $u = 0{,}0051$. Trong hình trực tuyến, một thanh trượt đặt hệ số tương quan $r$, bắt đầu từ 0,764. Khi $r$ vượt qua $u_2/u_1 = 0{,}229$, trung bình rời khỏi khoảng đó.
:::

## Sai số chung không bị trung bình hóa đi

Cái móc là một trường hợp may mắn: hai kết quả chịu ảnh hưởng của nó với độ mạnh khác nhau. Thường thì một sai số chung đi vào mọi kết quả theo cùng một cách, như khi hai phòng thí nghiệm dùng chung một chuẩn quy chiếu. Khi đó khoảng cách giữa các kết quả không cho biết gì về sai số ấy, và không cách lấy trọng số nào loại bỏ được nó. Hãy viết mỗi độ bất định thành một phần chung $u_s$ và một phần độc lập. Trung bình của các kết quả có chung hoàn toàn $u_s$ có $u^2(\bar{x}) \ge u_s^2$, dù bạn lấy bao nhiêu kết quả. Đây là mức sàn của @eq:rep-var-mean-rho, gặp lại lần nữa. Một trung bình coi các kết quả như vậy là độc lập sẽ tính sai số chung như thể mỗi kết quả tự rút sai số riêng của mình. Khi đó nó trung bình hóa sai số đi, nhưng chỉ trên giấy.

::: check chk:cmb-correlated
1. Hai kết quả có $u_1 = 2$, $u_2 = 1$ và $r = 0{,}6$. Trung bình có trọng số của chúng có nằm giữa hai giá trị không?
2. Với $u_1 = u_2 = u$ và $r$ bất kì, hãy chứng minh từ @eq:cmb-corr-mean rằng $a = 1/2$, và tìm $u^2(\bar{x})$.
3. Hai nhiệt kế hiệu chuẩn theo cùng một chuẩn quy chiếu đọc 20,13 °C và 20,17 °C. Trung bình của chúng có thể được biết tốt hơn chuẩn quy chiếu không?
:::
