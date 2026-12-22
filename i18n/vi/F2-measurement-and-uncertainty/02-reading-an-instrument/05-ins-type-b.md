---
title: Đánh giá loại B
source: content/F2-measurement-and-uncertainty/02-reading-an-instrument/05-ins-type-b.md
source_hash: "9233c504"
translator: agent
reviewed_by: ""
---

Mọi độ bất định chuẩn của chương này đều đến từ hiểu biết, không phải từ các số đọc lặp lại. Đó là điều GUM gọi là một **đánh giá loại B**: một cách đánh giá độ bất định chuẩn bằng bất kì phương tiện nào khác ngoài thống kê của một loạt số đọc [@jcgm2012vim]. Chương 3 trình bày loại kia, đánh giá loại A, từ độ tản của các số đọc lặp lại.

## Các nguồn

GUM liệt kê các thông tin mà một đánh giá loại B có thể dùng [@jcgm2008gum]:

- độ phân giải của màn hiển thị, như trong @sec:ins-resolution;
- một giấy chứng nhận hiệu chuẩn, như trong @sec:ins-calibration;
- thông số kĩ thuật của nhà sản xuất, hoặc sai số cho phép lớn nhất của một cấp chính xác;
- một giá trị lấy từ sổ tay, với độ bất định mà sổ tay cho hoặc độ chênh giữa các sổ tay;
- các phép đo trước đó, và kinh nghiệm về cách dụng cụ hoạt động.

Mỗi nguồn cho hoặc các biên hoặc một độ bất định đã nêu. Cách làm lần nào cũng như nhau. Tìm các biên hoặc độ bất định đã nêu. Chọn dạng mà thông tin cho phép: hình chữ nhật cho các biên trơ trọi, tam giác cho hiệu của hai lần làm tròn, chữ U cho một dao động, dạng chuẩn cho $U$ và $k$. Chia cho số chia của dạng đó. Ghi lại nguồn và lựa chọn, để người đọc có thể theo dõi.

## Một độ bất định loại B được biết tốt đến đâu?

Một độ bất định loại B dựa trên phán đoán, nên bản thân nó cũng bất định. Một màn hiển thị làm tròn cho các biên cứng, và $u = \delta x/\sqrt{12}$ được biết gần như chính xác. Con số "$\pm 0{,}5$ phần trăm" của một nhà sản xuất có thể là một số tròn thận trọng. Phán đoán của bạn khi đọc đến "một phần năm độ chia" có thể lệch tới một nửa. GUM đặt một con số cho mối nghi ngờ này. Nếu bạn cho rằng $u$ của bạn đáng tin đến một lượng tương đối $\Delta u/u$, nó được tính như một ước lượng có khoảng
$$ \nu \approx \frac{1}{2} \left( \frac{\Delta u}{u} \right)^{-2} $$
bậc tự do [@jcgm2008gum]. Một $u$ đáng tin đến 25 phần trăm có $\nu \approx 8$; một $u$ đáng tin đến 50 phần trăm có $\nu \approx 2$. Chương 13 dùng $\nu$ để chọn hệ số phủ của kết quả cuối cùng.

Quy tắc này cho thấy một độ bất định loại B về bản chất không tệ hơn một độ bất định loại A. Độ lệch chuẩn của năm số đọc có $\nu = 4$ bậc tự do (Chương 3), nên theo cùng quy tắc nó tự bất định khoảng 35 phần trăm. Hai loại là tên của hai cách đi đến một độ bất định chuẩn cùng một kiểu.
