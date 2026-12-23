---
title: Số rất lớn và số rất nhỏ
source: content/S14-motion-and-newtons-laws/01-measuring-motion/02-msr-powers-of-ten.md
source_hash: "5dbf4de1"
translator: agent
reviewed_by: ""
---

Chuyển động xảy ra trên nhiều thang thời gian. Màn trập của một máy ảnh nhanh mở trong khoảng một phần nghìn giây, 0,001 s. Một ngày kéo dài 86 400 s, và một năm khoảng 31 600 000 s. Các số có nhiều chữ số 0 khó đọc và dễ chép sai, nên các nhà khoa học viết chúng bằng lũy thừa của 10.

## Kí hiệu khoa học

Một số viết bằng **kí hiệu khoa học** là một số từ 1 đến 10 nhân với một lũy thừa của 10:
$$ a \times 10^{n}, \quad \text{với } 1 \le a < 10 \text{ và } n \text{ là số nguyên}. $$
Số mũ $n$ cho biết dấu phẩy thập phân dời đi bao nhiêu chỗ. Một $n$ dương dời nó sang phải, và một $n$ âm dời nó sang trái. Vì vậy
$$ 86\,400 = 8.64 \times 10^{4}, \qquad 0.001 = 1 \times 10^{-3}, \qquad 0.146 = 1.46 \times 10^{-1}. $$
Một lũy thừa có số mũ âm nghĩa là một chia cho lũy thừa đó: $10^{-3} = 1/10^{3} = 1/1000$. Trên máy tính bỏ túi, phím EE hoặc EXP nhập lũy thừa của 10: với $8{,}64 \times 10^{4}$, hãy bấm 8,64, EE, 4.

Để nhân hai số viết bằng kí hiệu khoa học, hãy nhân hai số đứng trước và cộng các số mũ. Để chia, hãy chia các số đứng trước và trừ các số mũ. Ví dụ,
$$ (3 \times 10^{4}) \times (4 \times 10^{-2}) = 12 \times 10^{2} = 1.2 \times 10^{3}. $$
Bước cuối đưa kết quả về lại kí hiệu khoa học, với một số từ 1 đến 10 đứng trước.

## Tiền tố

Một **tiền tố** đặt trước một đơn vị nhân đơn vị đó với một lũy thừa của 10. Một kilômét là $10^{3}$ mét, và một miligiây là $10^{-3}$ giây. Mỗi tiền tố có một kí hiệu đặt trước kí hiệu của đơn vị, như km và ms. Bảng dưới đây liệt kê các tiền tố của cuốn sách này; các tiền tố thông dụng cách nhau từng bước $10^{3}$, và xenti là ngoại lệ.

| Tiền tố | Kí hiệu | Thừa số | Ví dụ |
| --- | --- | --- | --- |
| giga | G | $10^{9}$ | 1 Gs khoảng 32 năm |
| mega | M | $10^{6}$ | 1 Mm ngắn hơn một chút so với khoảng cách theo đường thẳng từ Hà Nội đến Thành phố Hồ Chí Minh |
| kilô | k | $10^{3}$ | một cuộc chạy 5 km |
| xenti | c | $10^{-2}$ | một cái thước 30 cm |
| mili | m | $10^{-3}$ | các vạch 1 mm của một cái thước |
| micrô | µ | $10^{-6}$ | một vi khuẩn dài khoảng 1 µm |
| nanô | n | $10^{-9}$ | ánh sáng đi được khoảng 30 cm trong 1 ns |

Để đổi tiền tố, hãy thay nó bằng lũy thừa của 10 tương ứng: $\qty{250}{ms} = 250 \times 10^{-3}\ \mathrm{s} = \qty{0.250}{s}$. Không bao giờ đặt hai tiền tố cho một đơn vị: kilôgam đã có sẵn một tiền tố, nên một phần nghìn gam viết là mg, không viết µkg.

## Từ một cái chớp mắt đến một năm

Làm sao màn trập máy ảnh và một năm cùng nằm được trên một trục? @fig:msr-time-ladder cho thấy cách làm với một số thời gian của cuốn sách này. Ngắn nhất là màn trập máy ảnh, \qty{1}{ms}; phản xạ xuất phát của Bolt ở Berlin, \qty{0.146}{s}; và một cái chớp mắt, vài phần mười giây. Sau đó là 100 m của Bolt, \qty{9.58}{s}; một tiết học 45 phút; một ngày; và một năm. Mỗi bước dọc theo trục nhân thời gian với 10, nên các bước bằng nhau là các thừa số bằng nhau. Một trục kiểu này là một *thang lôga*. Một phần nghìn giây và một năm nằm vừa trên một trang, dù một năm dài gấp khoảng $3 \times 10^{10}$ lần.

::: figure fig:msr-time-ladder {fig=s14-01-time-ladder width=1 interactive=msr-powers-of-ten}
Các thời gian từ \qty{1}{ms} đến một năm trên một thang lôga, trong đó mỗi bước nhân thời gian với 10. Các dấu là màn trập máy ảnh, phản xạ xuất phát của Bolt, một cái chớp mắt, 100 m của anh, một tiết học, một ngày và một năm. Trên trang web, một thanh trượt di chuyển một dấu dọc theo trục và cho thời gian của dấu đó bằng kí hiệu khoa học, còn thanh trượt kia phóng to trục.
:::

@fig:msr-length-ladder làm điều tương tự cho độ dài, từ một vi khuẩn đến Trái Đất. Cơ học mà cuốn sách này dạy đúng trên toàn bộ cả hai thang. Nó chỉ sai ở những thang nhỏ hơn nhiều, bên trong nguyên tử, và ở những tốc độ gần tốc độ ánh sáng.

::: figure fig:msr-length-ladder {fig=s14-01-length-ladder width=1}
Các độ dài từ \qty{1}{µm} đến đường kính của Trái Đất trên một thang lôga. Các dấu là vi khuẩn, bề dày tờ giấy, móng tay, điện thoại, con người, đường chạy 100 m, cuộc chạy marathon và Trái Đất.
:::

## Bậc độ lớn

Nhiều khi chỉ cần biết độ lớn thô, và **bậc độ lớn** cho ta điều đó: đó là lũy thừa của 10 gần đại lượng nhất trên thang lôga. Viết số đó bằng kí hiệu khoa học, $a \times 10^{n}$. Bậc độ lớn của nó là $10^{n}$ nếu $a$ nhỏ hơn 3,16, và là $10^{n+1}$ nếu $a$ bằng hoặc lớn hơn 3,16. Ranh giới 3,16 là căn bậc hai của 10, điểm giữa của một bước trên thang lôga. Vì vậy 9,58 s của Bolt có bậc độ lớn $10^{1}$ s, còn một ngày, $8{,}64 \times 10^{4}$ s, có bậc độ lớn $10^{5}$ s. Hai đại lượng cùng bậc độ lớn khác nhau ít hơn khoảng 10 lần.

Trước một phép tính, bậc độ lớn thường cho bạn đủ những gì cần biết: hiệu ứng nào lớn và hiệu ứng nào có thể bỏ qua. Nó cũng bắt được lỗi: nếu thời gian bạn tính cho một cuộc chạy 100 m có bậc độ lớn $10^{3}$ s, thì đã có chỗ sai.

::: example ex:msr-life (Số giây trong một đời người)
Tìm số giây trong một đời người dài 80 năm, và bậc độ lớn của nó. Bỏ qua các ngày nhuận.

Một năm có 365 ngày, một ngày có 24 giờ và một giờ có 3600 s. Vì vậy
$$ 80 \times 365 \times 24 \times \qty{3600}{s} = \qty{2.52e9}{s}. $$
Số đứng trước, 2,52, nhỏ hơn 3,16, nên bậc độ lớn là $10^{9}$ s, một tỉ giây. Khi tính cả các ngày nhuận, kết quả tăng ít hơn 0,1 phần trăm, nên bậc độ lớn không đổi.

Kiểm tra bằng một phép đếm thô: một năm khoảng $3 \times 10^{7}$ s, và 80 năm khoảng $80 \times 3 \times 10^{7} = 2{,}4 \times 10^{9}$ s. Kết quả này phù hợp.
:::

::: check chk:msr-powers
1. Viết \qty{0.00025}{s} và \qty{42195}{m} bằng kí hiệu khoa học.
2. Viết \qty{3.5}{km} theo mét và \qty{40}{ms} theo giây.
3. Bậc độ lớn của số ngày trong một đời người dài 80 năm là bao nhiêu?
:::
