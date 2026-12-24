---
title: "Nhiệt dung của chất rắn"
source: content/T1-thermal-physics/04-heat-capacity-and-latent-heat/05-cal-dulong-petit.md
source_hash: "c400b9d5"
translator: agent
reviewed_by: ""
---

Tính theo kilôgam, nhôm cần nhiệt lượng gấp bảy lần chì, nhưng tính theo mol thì hai chất cần gần như bằng nhau (@sec:cal-heat-capacity). Đó là trùng hợp, hay là quy luật chung cho mọi chất rắn? Năm 1819, Petit và Dulong đặt câu hỏi này với nhiệt dung riêng của mười ba nguyên tố. Mục này đọc bảng số liệu của hai ông, kiểm tra định luật của họ và chỉ ra chỗ định luật sai.

## Bảng số liệu năm 1819

Petit và Dulong đo nhiệt dung riêng của các nguyên tố rắn gần nhiệt độ phòng bằng phương pháp làm nguội. Họ cho mỗi giá trị so với nước, nên đơn vị của họ là nhiệt dung riêng của nước. Bên cạnh, họ ghi khối lượng tương đối của nguyên tử, lấy nguyên tử oxi làm một. Rồi họ nhân hai số với nhau.

::: experiment xp:cal-petit-dulong (Nhiệt dung riêng của mười ba nguyên tố)
Petit và Dulong đo nhiệt dung riêng của mười ba nguyên tố rắn, từ bitmut tới lưu huỳnh. Họ nhân mỗi giá trị với khối lượng tương đối của nguyên tử nguyên tố đó. Cả mười ba tích đều nằm trong khoảng \qty{2.1}{\%} quanh giá trị trung bình, với độ phân tán \qty{1.3}{\%} [@petit1819, p. 403].
:::

Bảng dưới đây chép lại các số của họ, thêm một cột cuối. Muốn đổi một tích sang đơn vị ngày nay, nhân với 16, khối lượng mol của oxi tính bằng \unit{g/mol}. Rồi nhân với \qty{4.186}{J/(g.K)}, nhiệt dung riêng của nước. Kết quả là nhiệt dung của một mol nguyên tử, tính bằng \unit{J/(mol.K)}.

| Nguyên tố | $c$ (nước = 1) | khối lượng (O = 1) | tích | $C_\mathrm{m}$ (J/(mol K)) |
| --- | --- | --- | --- | --- |
| bitmut | 0,0288 | 13,30 | 0,3830 | 25,65 |
| chì | 0,0293 | 12,95 | 0,3794 | 25,41 |
| vàng | 0,0298 | 12,43 | 0,3704 | 24,81 |
| platin | 0,0314 | 11,16 | 0,3740 | 25,05 |
| thiếc | 0,0514 | 7,35 | 0,3779 | 25,31 |
| bạc | 0,0557 | 6,75 | 0,3759 | 25,18 |
| kẽm | 0,0927 | 4,03 | 0,3736 | 25,02 |
| telu | 0,0912 | 4,03 | 0,3675 | 24,61 |
| đồng | 0,0949 | 3,957 | 0,3755 | 25,15 |
| niken | 0,1035 | 3,69 | 0,3819 | 25,58 |
| sắt | 0,1100 | 3,392 | 0,3731 | 24,99 |
| coban | 0,1498 | 2,46 | 0,3685 | 24,68 |
| lưu huỳnh | 0,1880 | 2,011 | 0,3780 | 25,32 |

Nhiệt dung riêng trải từ 0,0288 tới 0,188, chênh nhau 6,5 lần. Các tích chỉ nằm giữa 0,3675 và 0,3830. Trung bình của chúng là 0,3753, tức
$$ 0.3753 \times 16 \times \qty{4.186}{J/(g.K)} = \qty{25.1}{J/(mol.K)} = 1.008 \times 3R . $$
@fig:cal-dulong-petit vẽ mỗi tích theo đơn vị $3R = \qty{24.94}{J/(mol.K)}$. Hai ông rút ra một kết luận táo bạo: « Les atomes de tous les corps simples ont exactement la même capacité pour la chaleur » [@petit1819, p. 405]. Nguyên tử của mọi đơn chất có đúng cùng một nhiệt dung.

::: figure fig:cal-dulong-petit {fig=t1-04-dulong-petit width=0.9}
Bảng của Petit và Dulong [@petit1819, p. 403], đổi thành nhiệt dung của một mol nguyên tử theo đơn vị $3R$. Các nguyên tố xếp theo thứ tự trong bảng. Thanh sai số là \qty{1}{\%}, nhỏ hơn độ phân tán một chút. Chấm rỗng của platin là tích của hai cột in sẵn, khác với tích được in.
:::

Có một hàng nhân không ra. Với platin, $0{,}0314 \times 11{,}16 = 0{,}3504$, chứ không phải 0,3740 như bản in. Một trong ba số hẳn bị in sai, nhưng trang sách không cho biết số nào. Bộ dữ liệu của sách này đánh dấu hàng đó và giữ nguyên các giá trị in.

## Khối lượng được chọn cho khớp

Năm 1819 chưa ai đếm được số nguyên tử trong một hợp chất. Các nhà hoá học biết \qty{8}{g} oxi kết hợp với \qty{1}{g} hiđro thành nước. Nhưng nước có một hay hai nguyên tử hiđro cho mỗi nguyên tử oxi thì họ phải đoán. Vì thế khối lượng nguyên tử chỉ được biết sai khác một hệ số đơn giản, như 2 hay $\tfrac12$. Petit và Dulong nói rõ điều này ngay trên trang có bảng.

Ở chỗ khối lượng còn ngờ, họ chọn giá trị khớp với định luật của mình. Ngày nay ta có thể đối chiếu lựa chọn ấy với khối lượng nguyên tử của IUPAC [@prohaska2022]. Phần lớn đều đúng. Có hai chỗ sai. Telu của họ nặng $4{,}03 \times 16 = 64{,}5$, còn ngày nay là 127,6, gấp đôi. Coban của họ nặng $2{,}46 \times 16 = 39{,}4$, còn ngày nay là 58,9, gấp rưỡi.

Thế nhưng cả hai tích đều khớp định luật. Vậy nhiệt dung riêng họ đo cho hai chất này phải quá cao, gần đúng theo cùng các hệ số ấy. Với coban, bảng JANAF cho $C_\mathrm{m} = \qty{24.80}{J/(mol.K)}$ [@chase1998]. Chia cho \qty{58.93}{g/mol} được \qty{0.421}{J/(g.K)}, tức 0,101 lần của nước. Giá trị 0,1498 của họ cao gấp 1,49 lần. Vì sao nó cao như vậy, bảng số không cho biết.

Như thế ở hai hàng của bảng, hai số sai bù trừ nhau. Định luật không sai ở đó, nhưng hai hàng này ủng hộ nó ít hơn vẻ ngoài. Mười một hàng còn lại không mắc lỗi này.

## Định luật

Các phép đo về sau xác nhận định luật cho phần lớn nguyên tố rắn gần nhiệt độ phòng. Suốt nhiều thập kỉ sau đó, các nhà hoá học dùng nó như Petit và Dulong đã làm, để chọn giữa các khối lượng nguyên tử có thể có.

::: law law:cal-dulong-petit (Định luật Dulong và Petit) {evidence=xp:cal-petit-dulong}
Định luật Dulong và Petit: gần nhiệt độ phòng, nhiệt dung mol của phần lớn nguyên tố rắn xấp xỉ
$$ C_\mathrm{m} \approx 3R = \qty{24.9}{J/(mol.K)} . $$ {#eq:cal-dulong-petit}
:::

Các bảng hiện đại cũng đồng ý. Ở \qty{298}{K}, bảng JANAF cho $0{,}98 \times 3R$ với đồng, $0{,}97 \times 3R$ với nhôm, $1{,}01 \times 3R$ với sắt và $1{,}08 \times 3R$ với chì [@chase1998]. Mỗi nguyên tử trong chất rắn dao động quanh vị trí của nó theo ba phương. Vật lí cổ điển cho mỗi nguyên tử năng lượng trung bình $3k_\mathrm{B}T$, nên mỗi mol có $3RT$. Q1 giải thích điều này, còn T2 suy ra nó từ sự chia sẻ năng lượng giữa các chuyển động của nguyên tử.

::: example ex:cal-copper (Đồng và định luật)
Đồng có $c = \qty{385}{J/(kg.K)}$ và $M = \qty{63.546}{g/mol}$ [@chase1998]. Tìm nhiệt dung mol của đồng và so với $3R$.

*Giải.* Theo @eq:cal-molar,
$$ C_\mathrm{m} = Mc = \qty{0.063546}{kg/mol} \times \qty{385}{J/(kg.K)} = \qty{24.5}{J/(mol.K)} . $$
Tính theo đơn vị $R$, giá trị này là $24{,}5/8{,}314 = 2{,}94$, nên $C_\mathrm{m} = 0{,}98 \times 3R$.

*Kiểm tra.* Petit và Dulong tìm được 0,3755 cho đồng, ứng với $0{,}3755 \times 16 \times 4{,}186 = \qty{25.1}{J/(mol.K)}$. Hai giá trị lệch nhau \qty{3}{\%}, khoảng gấp đôi độ phân tán trong bảng của họ.
:::

## Chỗ định luật sai

Làm lạnh chất rắn xuống thấp hơn nhiều so với nhiệt độ phòng thì nhiệt dung của nó giảm. @fig:cal-cold-solids vẽ đồng và chì từ \qty{100}{K} tới \qty{600}{K}. Chì vẫn gần $3R$ tới tận \qty{100}{K}, ở đó nó có $0{,}98 \times 3R$. Đồng giảm mạnh hơn nhiều. Ở \qty{200}{K} đồng có \qty{22.6}{J/(mol.K)}, và ở \qty{100}{K} chỉ còn \qty{16.0}{J/(mol.K)}, tức $0{,}64 \times 3R$ [@chase1998].

::: figure fig:cal-cold-solids {fig=t1-04-cold-solids width=0.9}
Nhiệt dung mol đẳng áp của đồng rắn và chì rắn, theo bảng JANAF [@chase1998]. Đường nét đứt là $3R$. Thanh sai số \qty{1}{\%} nằm khuất dưới các chấm. Chì vẫn gần $3R$ tới \qty{100}{K}, còn đồng giảm xuống thấp hơn nhiều.
:::

Kim cương sai ngay ở nhiệt độ phòng. Weber đo nó năm 1875 và tìm được khoảng \qty{6}{J/(mol.K)} gần \qty{300}{K}, bằng một phần tư $3R$ [@weber1875]. Khi nung tới \qty{1258}{K}, kim cương của ông đạt \qty{23.0}{J/(mol.K)}, cuối cùng cũng gần $3R$. Bo và silic cũng thiếu hụt theo cùng cách.

Nguyên tử nhẹ gắn bằng liên kết cứng sai trước tiên. Nguyên tử nặng gắn bằng liên kết mềm, như trong chì, giữ đúng định luật tới nhiệt độ thấp. Vật lí cổ điển không giải thích được điều này. Nó cho mỗi dao động cùng một phần năng lượng ở mọi nhiệt độ, nên luôn ra $3R$. Lời giải cần đến vật lí lượng tử, mà Einstein lần đầu áp dụng cho chất rắn năm 1907 [@einstein1907]. T2 và Q1 kể tiếp câu chuyện.

::: check chk:cal-dulong-petit
1. Tìm nhiệt dung mol của nhôm từ $c = \qty{897}{J/(kg.K)}$ và $M = \qty{26.98}{g/mol}$, theo đơn vị $3R$.
2. Dùng định luật để dự đoán nhiệt dung riêng của vàng, với $M = \qty{196.97}{g/mol}$.
3. Petit và Dulong cho telu nhiệt dung riêng 0,0912. Với khối lượng ngày nay \qty{127.6}{g/mol}, định luật dự đoán giá trị nào, theo đơn vị của họ?
4. Với platin, khối lượng nào làm nhiệt dung riêng in sẵn 0,0314 cho ra tích in sẵn 0,3740?
5. Ở \qty{100}{K}, cần bao nhiêu nhiệt lượng để làm \qty{1}{mol} đồng ấm thêm \qty{1}{K}? Với \qty{1}{mol} chì thì cần bao nhiêu?
:::
