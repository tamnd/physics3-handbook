---
title: Ghi chú
source: content/E4-electrodynamics/03-fields-in-matter/notes.md
source_hash: "ccecee0a"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1837, Faraday phát hiện rằng một chất cách điện đặt giữa hai bản của một tụ điện làm thay đổi lượng điện tích mà chúng giữ được. Ông làm hai tụ điện cầu giống nhau, lấp đầy khe của một tụ bằng sen-lắc, thuỷ tinh hoặc lưu huỳnh, rồi chia một lượng điện tích cho hai tụ. Ông gọi tỉ số ấy là khả năng cảm ứng riêng của chất cách điện [@faraday1838]. Ông hình dung các hạt của chất cách điện bị phân cực, với các điện tích của chúng bị kéo tách ra dọc theo các đường sức, và đó chính là hình ảnh của chương này.
:::

::: note {for=history}
Năm 1850, Ottaviano Mossotti tiếp nhận hình ảnh của Faraday. Ông mô hình hoá một chất cách điện như những quả cầu dẫn điện nhỏ trong một không gian trống, và tìm ra thừa số $(\varepsilon_\mathrm{r} - 1)/(\varepsilon_\mathrm{r} + 2)$ cho nó. Năm 1879, Rudolf Clausius đi tới cùng dạng ấy cho các phân tử. Ludvig Lorenz năm 1869 và Hendrik Lorentz năm 1878, mỗi người làm độc lập, tìm ra cùng dạng ấy cho bình phương của chiết suất. Về sau Lorentz trình bày phép suy ra với mặt cầu tưởng tượng trong các bài giảng của ông về lí thuyết electron [@lorentz1909].
:::

::: note {for=history}
Năm 1912, Debye nhận thấy rằng một số chất không tuân theo Clausius và Mossotti khi bị đun nóng, và giải thích điều đó bằng các phân tử mang sẵn một lưỡng cực riêng [@debye1912b]. Công thức của ông thất bại với các chất lỏng phân cực, và với nước nó dự đoán một chất sắt điện. Năm 1936, Onsager tìm ra nguyên nhân, đó là trường phản ứng quay cùng với phân tử [@onsager1936]. Ba năm sau, Kirkwood thêm vào trật tự của các phân tử bên cạnh [@kirkwood1939].
:::

::: note {for=history}
Vào những năm 1820, Ampère hình dung từ tính của sắt như những dòng điện nhỏ chạy vòng trong các phân tử của nó, đó là hình ảnh dòng điện liên kết. Poisson thì làm việc với các điện tích từ, một mật độ trong khối và trên mặt của một nam châm, đó là hình ảnh của $\nabla\cdot\mathbf{H} = -\nabla\cdot\mathbf{M}$. Maxwell dùng cả hai trong chuyên luận năm 1873 của ông, với $\mathbf{B} = \mathbf{H} + 4\pi\mathbf{M}$ trong hệ đơn vị thời ấy. Năm 1945, Osborn tính các hệ số khử từ của mọi elipxoit, dưới dạng bảng và đồ thị cho những người chế tạo nam châm [@osborn1945].
:::

## Đi tiếp đến đâu

Chương 4 tìm $\mathbf{B}$ từ thế vectơ, cách này cho trường của các dòng điện liên kết của một nam châm bất kì dưới dạng một tổng trên khối và trên mặt của nó. Chương 6 cho trường biến thiên theo thời gian, và độ phân cực hoá trở thành một đáp ứng phụ thuộc vào tần số, nên giá trị tĩnh 78 của nước giảm xuống giá trị quang học 1,78. Độ từ thẩm của một kim loại cũng giảm theo cách ấy, và ở tần số cao một màn chắn từ bằng sắt trở thành một màn chắn bằng đồng. Chương 11 dùng độ phân cực hoá của một quả cầu nhỏ cho sự tán xạ ánh sáng, và giải thích màu xanh của bầu trời. Nguồn gốc độ từ hoá của sắt, tương tác trao đổi giữa các spin của các electron trong nó, cần đến cơ học lượng tử và thuộc về C1, tập sách về vật lí chất rắn.

## Dữ liệu

Các hằng số lấy từ `constants.yaml` (CODATA 2022). Độ điện thẩm của heli, argon và nitơ là các giá trị do Maryott và Buckley khuyến nghị ở \qty{20}{°C} và áp suất một atmôtphe. Độ phân cực mol của cacbon tetraclorua và của hơi nước, cùng mômen của nước, lấy từ cùng bảng đó [@maryott1953]. Các độ phân cực hoá lí thuyết là của Schwerdtfeger và Nagle [@schwerdtfeger2019], được đổi đơn vị với một đơn vị nguyên tử bằng \qty{0.1481847e-30}{m^3}. Khối lượng riêng của cacbon tetraclorua lỏng và của nước, cùng chiết suất của cacbon tetraclorua, lấy từ CRC Handbook [@haynes2016]. Độ điện thẩm của cacbon tetraclorua lỏng lấy từ bảng của Maryott và Smith [@maryott1951]. Độ điện thẩm của nước là của Malmberg và Maryott, trong bộ dữ liệu `malmberg-water` [@malmberg1956]. Các độ điện thẩm ở phần mở đầu, 3 với dầu ăn và 78 với nước, đã được làm tròn. Vectơ phân cực của bari titanat lấy từ Kittel [@kittel2005]. Các hệ số khử từ của các phỏng cầu là của Osborn [@osborn1945]. Cảm ứng từ dư và độ từ thẩm hồi phục của nam châm neodymi-sắt-bo là các giá trị điển hình lấy từ Coey [@coey2010]. Độ điện thẩm của dầu ngô lấy từ Shah và các cộng sự [@shah2011], và phép khớp trong bài thực hành theo Taylor [@taylor1997]. Các số đọc của bài thực hành là mô phỏng, với nhiễu của một đồng hồ đo rẻ tiền.

## Các sách khác

Griffiths [@griffiths2017, Chương 4 và 6] trình bày sự phân cực, $\mathbf{D}$, điện môi tuyến tính, quả cầu trong trường, lực tác dụng lên chất điện môi, $\mathbf{M}$, các dòng điện liên kết và $\mathbf{H}$, ở mức của chương này. Purcell và Morin [@purcell2013, Chương 10] xây dựng sự phân cực từ các phân tử, và trình bày trường bên trong một quả cầu bị phân cực cùng hệ thức Clausius-Mossotti. Jackson [@jackson1999, Chương 4] có các bài toán biên với điện môi, độ phân cực hoá phân tử cùng trường định xứ, và năng lượng. Kittel [@kittel2005, Chương 16] trình bày trường định xứ trong tinh thể và các chất sắt điện. Landau và Lifshitz [@landau1984, Chương II] trình bày đầy đủ nhiệt động lực học của điện môi và các lực tác dụng lên chúng. Coey [@coey2010, Chương 2 và 11] trình bày trường khử từ, chu trình của một nam châm vĩnh cửu và điểm làm việc của nó, cùng dữ liệu cho các vật liệu thực.
