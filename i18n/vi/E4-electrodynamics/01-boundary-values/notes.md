---
title: Ghi chú
source: content/E4-electrodynamics/01-boundary-values/notes.md
source_hash: "6790fc44"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
George Green, một người xay bột ở Nottingham gần như không được học hành, in tiểu luận về điện của ông năm 1828 cho khoảng năm mươi người đặt mua [@green1828]. Tiểu luận đặt tên cho hàm thế và chứng minh các đẳng thức giữa tích phân trên một thể tích và tích phân trên mặt bao của nó, những đẳng thức mà phép chứng minh @der:bnd-uniqueness dùng đến. Hầu như không ai đọc nó. William Thomson tìm được một bản năm 1845, ít lâu sau khi rời Cambridge, và vài năm sau cho in lại nó trên một tạp chí Đức.
:::

::: note {for=history}
Cũng năm đó, Thomson, khi ấy hai mươi mốt tuổi, viết thư cho Liouville về một điện tích đặt gần một quả cầu dẫn điện [@thomson1845]. Điện trường của nó là điện trường của điện tích ấy và của một điện tích thứ hai bên trong quả cầu, tại điểm mà phép nghịch đảo qua mặt cầu cho. Về sau ông gọi đó là phương pháp ảnh điện. Tính duy nhất của nghiệm, điều Thomson rút ra từ công trình của Green, là cái khiến phương pháp này không chỉ là một phỏng đoán.
:::

::: note {for=history}
Faraday thả một quả cầu đồng thau tích điện, treo bằng sợi tơ, vào một thùng đá bằng thiếc đặt trên một giá cách điện [@faraday1843]. Một điện nghiệm lá vàng đo điện tích ở mặt ngoài thùng. Số chỉ tăng lên khi quả cầu đi vào. Khi quả cầu đã vào sâu trong thùng, số chỉ không đổi dù quả cầu treo ở đâu, kể cả khi nó chạm đáy. Định lí duy nhất thứ hai giải thích điều đó, còn miệng thùng là lí do số chỉ thay đổi khi quả cầu ở gần vành.
:::

::: note {for=history}
Samuel Earnshaw đọc bài báo của ông năm 1839 và in nó năm 1842 [@earnshaw1842]. Khi ấy ông là thầy dạy toán tư ở Cambridge, về sau là một mục sư ở Sheffield. Ông muốn biết lực nào giữ các hạt của ête truyền sáng ở yên chỗ. Ông thấy rằng các hạt chịu lực giảm theo bình phương nghịch đảo của khoảng cách không thể nằm cân bằng bền. Ông kết luận rằng lực của ête phải thuộc một loại khác. Kết quả ấy sống lâu hơn ête. Nó là một trong những lí do vật lí cổ điển không giải thích được sự bền vững của vật chất.
:::

::: note {for=history}
Đầu những năm 1950, Wolfgang Paul và các học trò ở Bonn chế tạo một bộ lọc khối lượng gồm bốn thanh với điện áp xoay chiều. Sau đó họ chế tạo các bẫy giữ ion theo cả ba chiều [@paul1990]. Paul chia giải Nobel vật lí năm 1989 với Norman Ramsey và Hans Dehmelt. Dehmelt đã giữ từng electron riêng lẻ trong một bẫy Penning và đo mômen từ của chúng. Ngày nay các ion đơn lẻ trong bẫy Paul thuộc số những đồng hồ chính xác nhất, và được dùng để lưu trữ các bit lượng tử.
:::

::: note {for=history}
Tàu *Carnegie* là một du thuyền của Viện Carnegie ở Washington, được đóng gần như không dùng sắt để có thể đo từ trường của Trái Đất trên biển. Từ năm 1915, các chuyến đi biển của nó còn đo cả điện trường trên các đại dương. Dù con tàu ở đâu, điện trường cũng tăng và giảm theo cùng một giờ quốc tế, và năm 1929 Whipple đã gắn đường cong theo giờ này với các cơn dông trên các lục địa [@harrison2020]. Con tàu bị cháy ở cảng Apia, Samoa, vào tháng Mười Một năm 1929, trong chuyến đi thứ VII. Các giá trị theo giờ của chuyến đi đó được in năm 1946 và đến nay vẫn là chuẩn tham chiếu cho mạch điện toàn cầu.
:::

## Đi tiếp đến đâu

Tính duy nhất quay lại trong mọi chương của E4 giải một bài toán tĩnh. Chương 2 khai triển thế ở xa một hệ điện tích thành các đa cực, và tìm lại lực hút $1/d^5$ của một quả cầu trung hoà như lực tác dụng lên một lưỡng cực cảm ứng. Chương 3 đặt các vật điện môi vào điện trường. Chương 5 tìm lực tác dụng lên một vật dẫn từ ứng suất của điện trường trên mặt nó, tức là phép kiểm tra của @ex:bnd-sphere làm cho trường hợp tổng quát. Chương 7 bắt đầu từ ống của @sec:bnd-slots và tìm các mode và ngưỡng cắt của ống dẫn sóng. Lưới tính của @sec:bnd-relaxation phát triển thành các phương pháp số của F5. Bẫy ion trở lại trong các tập về lượng tử, nơi ion bị bẫy là một đồng hồ và một bit lượng tử.

## Dữ liệu

Các hằng số lấy từ `constants.yaml` (CODATA 2022). Khối lượng của $^{40}\mathrm{Ca}^+$ là \qty{39.96}{u}, tức là \qty{6.64e-26}{kg}; của $^{171}\mathrm{Yb}^+$ là \qty{170.94}{u}. Đường dây là một thiết kế điển hình cho \qty{400}{kV}, không phải một đường dây cụ thể nào. Ba pha của nó treo cách nhau \qty{8}{m}, ở độ cao \qty{12}{m} giữa khoảng cột, mỗi pha là một bó bốn dây cáp có bán kính tương đương \qty{0.21}{m}. Ở các cột, dây thật treo cao hơn, nên điện trường ở mặt đất lớn nhất ở giữa khoảng cột. Mức tham chiếu \qty{5}{kV/m} cho công chúng ở \qty{50}{Hz} là mức của bộ hướng dẫn năm 2010 [@icnirp2010]. Độ dẫn điện của đất vào khoảng từ \qty{1e-3}{S/m} khi khô đến \qty{1e-2}{S/m} khi ẩm, với độ điện thẩm tương đối gần 10. Ở mực nước biển, không khí bị đánh thủng ở gần \qty{3}{MV/m} giữa hai điện cực phẳng đặt xa nhau. Ở mặt một dây bán kính \qty{1}{mm}, nó cần khoảng gấp đôi, và qua các khe hẹp dưới một milimét thì cần nhiều hơn nữa [@peek1929]. Lò vi sóng hoạt động ở \qty{2.45}{GHz}, ứng với bước sóng \qty{12.2}{cm}. Các đường cong của tàu *Carnegie* là các hàm điều hoà khớp trong Bảng 2 của Harrison [@harrison2020], mỗi hàm có bốn hoạ âm, trong bộ dữ liệu `carnegie-curve`; các giá trị theo giờ là giá trị của các hàm khớp ấy tại các nửa giờ. Thế của lớp không khí trên cao và dòng điện khi trời quang lấy từ bài tổng quan của Rycroft và cộng sự [@rycroft2000]. Độ dẫn điện của nước máy, \qty{0.05}{S/m}, và điện dung của lớp kép, \qty{0.1}{F/m^2}, là các giá trị điển hình; cả hai đều thay đổi theo loại nước và theo trạng thái của mặt kim loại.

## Các sách khác

Griffiths [@griffiths2017, Chapter 3] trình bày các định lí duy nhất cùng phép chứng minh trong vài trang. Ông cũng trình bày ảnh điện của mặt phẳng và quả cầu, phép tách biến trong hộp và quanh quả cầu, với nhiều bài tập ở mức này. Purcell và Morin [@purcell2013, Chapter 3] có cùng các ý ấy, và nói nhiều hơn về tụ điện và năng lượng của vật dẫn. Jackson [@jackson1999, Chapters 1 to 3] phát biểu các điều kiện biên bằng hàm Green, và có ảnh điện của quả cầu nối đất và quả cầu cô lập. Ông giải bài toán hộp, góc nhị diện và ống với đầy đủ các hàm đặc biệt. Các chương sau của ông dùng hệ đơn vị Gauss. Lí thuyết hàm điều hoà, nguyên lí cực đại và bài toán Dirichlet có trong math3:N9.

Feynman [@feynman1964, Chapter 9] kể câu chuyện về mạch điện toàn cầu, đường cong Carnegie và các cơn dông. Landau và Lifshitz [@landau1984, §4] giải bài toán elipxôit dẫn điện trong điện trường đều và cho các hệ số $n$ với mọi hình dạng. Press và cộng sự [@press2007, §20.5] trình bày phương pháp hồi phục và cách chọn $\omega$ cho phương pháp hồi phục quá mức.
