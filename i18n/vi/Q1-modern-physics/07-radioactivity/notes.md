---
title: Ghi chú
source: content/Q1-modern-physics/07-radioactivity/notes.md
source_hash: "020a0aa9"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1899, Rutherford đặt tên cho tia alpha và tia beta [@rutherford1899]. Ông đã thấy một lá nhôm mỏng chặn được loại tia này mà không chặn được loại kia. Năm 1900, Paul Villard tìm ra loại tia thứ ba, loại không bị nam châm làm lệch, và về sau Rutherford gọi nó là tia gamma. Cũng năm đó, Rutherford đo sự suy giảm của dòng điện thoron và viết ra định luật hàm mũ [@rutherford1900]. Năm 1903, ông làm lệch tia alpha trong điện trường và từ trường mạnh, và thấy chúng mang điện dương [@rutherford1903].
:::

Năm 1902 và 1903, ở Đại học McGill tại Montreal, Rutherford và Frederick Soddy đưa ra một ý tưởng táo bạo. Mỗi nguyên tử của một nguyên tố phóng xạ tự biến đổi thành nguyên tử của một nguyên tố khác. Suốt một thế kỉ, các nhà hoá học vẫn cho rằng nguyên tố không bao giờ biến đổi. Định luật xác suất không đổi làm cho ý tưởng ấy trở nên cụ thể: mỗi giây có một tỉ lệ cố định các nguyên tử bị biến đổi.

Ở Manchester, năm 1908, Rutherford và Geiger đếm từng hạt alpha một và đo điện tích của chúng [@rutherford1908]. Cùng năm đó, Rutherford nhận giải Nobel hoá học cho công trình về sự phân rã của các nguyên tố. Năm 1909, cùng với Royds, ông chứng tỏ hạt alpha trở thành heli [@rutherford1909]. Năm 1910, Rutherford và Geiger kiểm tra tính ngẫu nhiên của các phân rã, và Harry Bateman đưa ra định luật Poisson trong một ghi chú kèm theo bài báo của họ [@rutherford1910]. Năm 1928, Geiger và Walther Müller chế tạo ống đếm phát ra tiếng lách cách.

Bateman giải xong các chuỗi phân rã năm 1910 [@bateman1910], cũng là năm ông viết ghi chú về định luật Poisson. Năm 1928, Gamow giải thích quy tắc Geiger và Nuttall bằng hiệu ứng đường hầm [@gamow1928]. Ronald Gurney và Edward Condon cũng tìm ra cách giải thích ấy cùng lúc. Frederick Reines được trao chung giải Nobel vật lí năm 1995 nhờ việc phát hiện neutrino. Clyde Cowan đã mất từ năm 1974.

Willard Libby đo những tuổi cacbon phóng xạ đầu tiên vào năm 1949, trên gỗ lấy từ các lăng mộ Ai Cập đã biết niên đại. Ông nhận giải Nobel hoá học năm 1960. Trong lúc đo chì của các thiên thạch, Clair Patterson phát hiện ra rằng chì trong không khí của phòng thí nghiệm làm hỏng các mẫu của ông. Ông xây dựng một phòng sạch, rồi tiếp tục chứng tỏ rằng chì trong xăng đã lan ra khắp thế giới. Công trình của ông góp phần chấm dứt việc dùng xăng pha chì.

Năm 1928 tại Kiel, Hans Geiger và Walther Müller chế tạo ống kín có sợi dây mảnh. Ống rẻ và kêu to, và chỉ trong vài năm nó trở thành dụng cụ của mọi phòng thí nghiệm đếm phân rã.

## Ứng dụng ngày nay

Thiết bị báo khói chứa một nguồn americi 241. Tia alpha của nguồn làm không khí trong một buồng nhỏ dẫn điện, còn khói làm giảm dòng điện. Các nguồn coban 60 chữa khối u bằng tia gamma, và bệnh viện cho bệnh nhân dùng iot 131 để điều trị tuyến giáp. Bác sĩ lập kế hoạch cho từng liều bằng @eq:dcy-decay-law, vì độ phóng xạ giảm dần trong lúc nguồn nằm chờ trong kho.

Mọi số đếm của máy dò đều mang sai số nêu ở @sec:dcy-poisson. Một lần chụp xạ hình trong y học hạt nhân, một phép kiểm tra radon trong nhà ở và một phép đo nguồn yếu đều báo cáo kết quả dạng $N \pm \sqrt{N}$. Thời gian đếm được suy ra từ độ bất định mà bạn cần, như trong @exr:dcy-count-time.

Chu kì bán rã của các hạt nhân được tập hợp trong bảng đánh giá NUBASE2020 [@kondev2021]. Tệp số liệu của bảng cho chu kì bán rã đo được của hơn 2800 hạt nhân ở trạng thái cơ bản. Các giá trị này trải từ ngắn hơn một micrô giây rất nhiều đến dài hơn tuổi của Vũ trụ rất nhiều.

Bệnh viện dùng cân bằng nhất thời hằng ngày. Một máy chiết chứa molipđen 99, chu kì bán rã khoảng 66 giờ, trên một cột nhỏ. Hạt nhân con là tecnexi 99m, chu kì khoảng 6 giờ, được rửa ra mỗi sáng để chụp xương và tim. Theo @eq:dcy-tmax, lượng tecnexi lại đạt mức lớn nhất sau khoảng 23 giờ.

Ở nhiều nước, radon là nguyên nhân thứ hai gây ung thư phổi, sau thuốc lá [@who2009]. Để đo radon trong nhà, người ta đặt một máy dò nhỏ trong phòng vài ngày hoặc vài tháng. Máy cho biết độ phóng xạ trung bình của radon trong mỗi mét khối không khí.

Ngày nay các phòng thí nghiệm đếm trực tiếp các nguyên tử cacbon 14 bằng máy khối phổ gia tốc, và chỉ cần một miligam cacbon là đủ. Bác sĩ cân nhắc mỗi lần chụp với liều mà nó gây ra: theo @fig:dcy-doses, một lần chụp CT ngực cho liều xấp xỉ ba năm phông nền tự nhiên.

Bệnh viện và phòng thí nghiệm dùng máy đếm Geiger hằng ngày để kiểm tra mặt bàn, bàn tay và chất thải. Sau sự cố Fukushima năm 2011, nhiều người mua máy đếm nhỏ và công bố bản ghi phông của chính mình.

## Sách khác

Krane trình bày định luật phóng xạ, độ phóng xạ và ba loại phân rã ở mức của chương này [@krane2019]. Eisberg và Resnick nói thêm về lí thuyết phân rã alpha và phân rã beta [@eisberg1985]. Knoll là cuốn sách chuẩn về máy dò, và chương về thống kê số đếm trong sách của ông đi xa hơn @sec:dcy-poisson [@knoll2000]. F2 trình bày định luật Poisson và phép kiểm định $\chi^2$ như những công cụ phân tích số liệu (@sec:dis-poisson).

A1 dùng cùng đường đẳng thời của Patterson để tìm tuổi của Mặt Trời (@sec:str-energy-source).

## Thảo luận

- Hạt nhân không có trí nhớ, nhưng con người thì già đi. Một quần thể người sẽ ra sao nếu ai cũng có cùng xác suất chết trong mỗi năm?
- Hằng số phóng xạ không phụ thuộc nhiệt độ. Thế giới sẽ khác đi thế nào nếu nó phụ thuộc?
- Số đếm 100 có độ bất định 10, còn số đếm 10 000 chỉ có độ bất định 100. Vì sao số đếm lớn hơn lại cho sai số tương đối nhỏ hơn?
- Rutherford khớp một đường thẳng với $\ln I$, và chúng ta cũng vậy. Phép lấy lôgarit làm gì với độ tản mạn của các số đọc?
- Heli của Royds đến từ bên trong một thành thuỷ tinh. Thí nghiệm đã loại trừ heli lọt vào từ không khí như thế nào?
- Giá trị $\chi^2$ bằng 12,96 với 10 bậc tự do không chứng minh chắc chắn rằng các phân rã là ngẫu nhiên. Nếu $\chi^2$ bằng 40 thì kết quả ấy có thể cho Rutherford biết điều gì?
- Radon là khí hiếm. Vì sao điều đó khiến radon, chứ không phải radi, là mắt xích nguy hiểm của họ urani?
- Ellis và Wooster đo nhiệt, không đo electron. Vì sao nhiệt lượng kế là dụng cụ đúng để tìm xem năng lượng của phân rã beta đi đâu?
- Tuổi cacbon phóng xạ được tính ngược từ năm 1950, chứ không phải từ hôm nay. Điều gì đã xảy ra với cacbon 14 trong khí quyển sau năm 1950 khiến việc chọn một năm cố định trở nên hữu ích?
- Đường đẳng thời của Patterson giả thiết rằng trong hàng tỉ năm không có chì hay urani nào đi vào hoặc đi ra. Một thiên thạch đã mất một ít chì sẽ làm đường thẳng thay đổi thế nào?
- Bản ghi mô phỏng của thí nghiệm có tỉ số $s^2/\bar{n}$ bằng 1,17 khi có muối. Bạn cần gì để quyết định đó có phải do ngẫu nhiên không?
- Chuối, muối ăn kiêng và đá granit đều chứa kali 40 hoặc urani. Vì sao khó nói cho một người bạn hiểu liều bức xạ từ chúng là lớn hay nhỏ?

## Đi tiếp đến đâu

Chương này đã gọi tên ba loại tia, thiết lập định luật phóng xạ và kiểm tra tính ngẫu nhiên của từng phân rã riêng lẻ. Sau đó chương lần theo các hạt nhân con của một phân rã dọc xuống chuỗi phân rã, và tìm năng lượng của mỗi phân rã từ các khối lượng trong AME2020. Trong @sec:dcy-dating, định luật phóng xạ trở thành đồng hồ cho xương, dung nham và thiên thạch, và ta đặt ra các đơn vị đo liều bức xạ. Thí nghiệm ở @sec:dcy-geiger-lab kiểm tra cùng định luật Poisson ấy với tiếng lách cách trong chính phòng bạn. Chương 8 đặt các electron lên những quỹ đạo quanh hạt nhân. Các tập sau xem phân rã alpha là một hiệu ứng đường hầm, và phân rã beta là một tác dụng của tương tác yếu.
