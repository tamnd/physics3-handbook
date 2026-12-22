---
title: Kiểm tra một ước lượng
source: content/F1-estimation-scaling-and-dimensional-analysis/01-fermi-problems/05-fer-checking.md
source_hash: "3b4364bb"
translator: agent:f1
reviewed_by: ""
---

Bước cuối của một ước lượng là kiểm tra. Một ước lượng có hệ số bất định đưa ra một khẳng định mà số liệu kiểm tra được: giá trị thật nằm trong phạm vi hệ số đó quanh ước lượng, với tỉ lệ cược hai ăn một. Mục này kiểm tra hai ước lượng của chương với số liệu đã công bố, và hỏi một lần trượt có nghĩa là gì.

## Số thợ lên dây so với số đếm của chính phủ

Cục Thống kê Lao động Hoa Kỳ (BLS) đếm số người trong mỗi loại công việc, ở mỗi vùng đô thị, trong cuộc điều tra Thống kê Việc làm và Tiền lương theo Nghề (OEWS) [@bls2026]. Loại công việc chứa các thợ lên dây đàn piano là "thợ sửa chữa và lên dây nhạc cụ". Bộ số liệu `bls-oews-tuners` của cuốn sách này có số đếm tháng 5 năm 2025 cho cả nước và cho 11 vùng đô thị đông dân nhất, cùng dân số của mỗi vùng năm 2024 [@census2025].

Trước khi so sánh, hãy đọc xem số đếm đo cái gì. Nó khác với câu hỏi của @ex:fer-tuners ở ba điểm.

- Nó chỉ đếm người làm công. Một thợ tự làm chủ không có trong đó, và nhiều thợ lên dây đàn piano tự làm chủ.
- Nó đếm mọi thợ sửa chữa nhạc cụ, cả đàn guitar và đàn violin, không chỉ thợ lên dây đàn piano.
- Nó đến từ một cuộc điều tra một mẫu các chủ sử dụng lao động. Sai số chuẩn tương đối của số đếm ở Chicago là 40 %, và mỗi số đếm được làm tròn đến hàng chục.

Điểm khác thứ nhất làm số đếm quá nhỏ so với câu hỏi, và điểm thứ hai làm nó quá lớn. Không điểm nào được biết rõ. Vậy số đếm cũng không phải giá trị thật của $N$, và việc kiểm tra một ước lượng với nó chỉ có thể cho thấy sự khớp trong phạm vi một hệ số khoảng 1,5.

Ước lượng của @ex:fer-tuners không phụ thuộc vào thành phố ngoài dân số. Các thừa số của nó cho một thợ lên dây cho mỗi
$$ \frac{1}{h q t / k} = 60000 $$
người. Chicago, với 9,41 triệu người, được 157 thợ, và số đếm là 150. @fig:fer-tuners-bls so ước lượng với số đếm cho cả 11 vùng và cho cả nước.

::: figure fig:fer-tuners-bls {fig=f1-01-tuners-bls width=0.8}
Ước lượng số thợ lên dây đàn piano, một thợ cho mỗi 60 000 người, so với số đếm thợ sửa chữa và lên dây nhạc cụ tháng 5 năm 2025 [@bls2026], trên các trục logarit. Mỗi chấm là một vùng đô thị, và hình vuông là cả nước. Các thanh là một sai số chuẩn tương đối của số đếm. Đường liền là sự khớp, và dải tô màu là hệ số bất định 2,64 của ước lượng.
:::

Cả 12 điểm đều nằm trong dải. Với cả nước, với $3.40 \times 10^{8}$ người, ước lượng là 5670 và số đếm là 5380, một tỉ số 1,05. Tỉ số của 11 vùng đô thị chạy từ 0,67 ở Washington đến 1,98 ở Riverside. Độ trải của chúng trên thang logarit là 0,29, một hệ số 1,34.

Độ trải đó nhỏ. Nó nhỏ hơn độ trải của ước lượng, $s_N = 0.97$, và cỡ bằng các sai số chuẩn tương đối của số đếm, 19 % đến 40 %. Vậy số liệu không phân biệt được các thành phố: độ tản mát của các điểm phần lớn là nhiễu của cuộc điều tra. Cái mà số liệu kiểm tra là mức của ước lượng, và ở đó ước lượng khớp với số đếm trong phạm vi 5 %.

Sự khớp này tốt hơn mức ước lượng đáng được. Hệ số bất định của nó là 2,64, và sự khớp trong phạm vi 5 % là may mắn, được giúp bởi hai sai số của số đếm kéo theo hai hướng ngược nhau. Một lần kiểm tra khớp trong phạm vi hệ số bất định là một thành công. Một lần kiểm tra khớp tốt hơn nhiều không phải là dấu hiệu rằng phương pháp chính xác hơn mức quy tắc nói.

## Nước của New York

Lần kiểm tra thứ hai là cho @ex:fer-city-water. Bộ số liệu `city-water` có lượng nước dùng của Thành phố New York cho mỗi năm từ 1979 đến 2024, từ Sở Bảo vệ Môi trường [@nycdep2025]. Năm 2024, thành phố 8,48 triệu người dùng 1002 triệu galông Mỹ một ngày, 118 galông, tức 447 lít, cho mỗi người.

Cây A của @ex:fer-city-water cho $u r = 367$ lít cho mỗi người trong một ngày, với hệ số bất định 1,91. Khoảng là 192 đến 703 lít. Giá trị năm 2024 nằm trong khoảng, với tỉ số 1,22 so với ước lượng. Cây B, theo đường ống, cho $\qty{4.7e5}{m^3}$ cho một triệu người, tức 470 lít cho mỗi người, với tỉ số 0,95 so với giá trị năm 2024.

@fig:fer-nyc-water cho thấy lượng nước dùng cho mỗi người trong mỗi năm từ 1979, với khoảng của ước lượng là một dải. Lượng nước dùng đã giảm từ 806 lít năm 1979 xuống 447 lít năm 2024. Từ năm 1992 trở đi, mọi năm đều nằm trong dải. Trước đó, trong 10 trên 13 năm, lượng nước dùng cao hơn cận trên 703 lít.

::: figure fig:fer-nyc-water {fig=f1-01-nyc-water width=1}
Lượng nước dùng của Thành phố New York cho mỗi người trong một ngày, từ 1979 đến 2024, từ bộ số liệu `city-water` [@nycdep2025]. Đường thẳng là ước lượng của cây A, 367 lít, và dải tô màu là khoảng của nó, 192 đến 703 lít. Trước năm 1992, phần lớn các năm nằm trên dải.
:::

## Một lần trượt và điều nó cho bạn biết

Một ước lượng năm 1980 với cùng cây đó sẽ trượt: giá trị thật, 806 lít, bằng 2,2 lần ước lượng, nằm ngoài hệ số 1,91. Một lần trượt không phải là thất bại của phương pháp. Nó nói rằng một lá của cây đã sai cho thành phố đó trong năm đó, và nó hỏi lá nào.

Cây chỉ ra các ứng viên. Lượng nước dùng ở nhà, lá $u$, phụ thuộc vào bồn cầu và vòi sen: một bồn cầu của những năm 1970 tốn 13 đến 20 lít một lần xả, gấp hai hoặc ba lần một bồn cầu hiện đại. Tỉ số $r$ giữa thành phố và các hộ tính cả nước rò rỉ từ các đường ống cũ, và nước của công nghiệp. Một cây có nhánh thứ ba cho nước rò rỉ sẽ cho phép bạn kiểm tra ý thứ hai, với số liệu về chiều dài và tuổi của các đường ống. Riêng bộ số liệu không nói lá nào đã sai. Nó nói nên tìm ở đâu.

Ước lượng của Fermi ở Trinity cũng là một kiểu trượt. Con số 10 nghìn tấn của ông nhỏ hơn 2,5 lần so với giá trị năm 2021. Ông không viết ra một hệ số bất định, nhưng một mô hình của một vụ nổ từ một độ dài và một khoảng thời gian thì đúng trong phạm vi một hệ số vài lần. Một lần trượt 2,5 lần nằm trong khoảng mà một mô hình như vậy khẳng định. Một lần trượt 10 lần sẽ có nghĩa là một mô hình sai.

Quy tắc cho một lần kiểm tra khi đó là:

- Nếu số liệu nằm trong phạm vi hệ số bất định của ước lượng, ước lượng đạt. Đừng suy diễn thêm từ một sự khớp sát.
- Nếu số liệu nằm ngoài, hãy tìm lá sai, và sửa cây. Mỗi lần trượt dạy bạn một con số mà bạn chưa biết.
- Trước khi so sánh, hãy đọc xem số liệu đo cái gì. Một số đếm, một cuộc điều tra hay một đồng hồ đo có định nghĩa riêng và sai số riêng của nó, và chúng có thể lớn ngang sai số của ước lượng.

::: check chk:fer-checking
1. Với một thợ lên dây cho mỗi 60 000 người, hãy ước lượng số thợ lên dây của một vùng đô thị 2,5 triệu người. Cho khoảng với hệ số 2,64.
2. Số đếm ở Riverside là 40 và ước lượng là 79. Đây có phải là một lần trượt không? Cho tỉ số và so nó với hệ số bất định.
3. Nêu một lí do vì sao số đếm của BLS quá nhỏ so với câu hỏi của @ex:fer-tuners, và một lí do vì sao nó quá lớn.
:::
