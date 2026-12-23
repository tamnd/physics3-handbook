---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/06-pde/notes.md
source_hash: "0567dad2"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Jean le Rond d'Alembert viết phương trình của dây rung dưới dạng phương trình đạo hàm riêng năm 1747. Ông giải nó thành tổng của hai hình dạng chuyển động ngược chiều nhau [@dalembert1747]. Đó là @eq:pde-dalembert-general. Ông đòi hình dạng ban đầu phải cho bởi một công thức duy nhất. Năm 1748 Euler đáp rằng mọi hình dạng bàn tay tạo ra được đều chấp nhận được, kể cả hình có góc nhọn, như cú gảy ở @exr:pde-pluck. Sau đó Daniel Bernoulli khẳng định rằng mọi chuyển động của dây là tổng của các hàm sin. Cuộc tranh cãi của ba người về việc nghiệm được phép chứa những hàm nào kéo dài hàng chục năm. Nó trở lại khi Fourier dùng chuỗi của mình.
:::

::: note {for=history}
Joseph Fourier gửi một chuyên luận về sự truyền nhiệt tới Viện Hàn lâm Paris năm 1807. Lagrange nghi ngờ khẳng định của ông rằng mọi nhiệt độ ban đầu đều là tổng của các hàm sin, và chuyên luận không được in. Cuốn sách năm 1822 của ông [@fourier1822] phát biểu định luật nhiệt chảy xuôi theo gradient nhiệt độ. Sách viết ra phương trình truyền nhiệt @eq:pde-heat, và giải nó cho vòng xuyến, hình cầu và hình lập phương. Các chuỗi sin của ông là chuỗi Fourier của M2, Chương 9. Phép biến đổi nảy sinh từ chúng là chủ đề của Chương 3.
:::

::: note {for=history}
Adolf Fick, nhà sinh lí học trẻ ở Zürich, năm 1855 chuyển định luật nhiệt của Fourier sang muối trong nước [@fick1855]. Ông cho rằng thông lượng muối tỉ lệ với gradient nồng độ, điều cho ra @eq:pde-fick và @eq:pde-diffusion. Để kiểm tra, ông giữ đáy một ống nước luôn bão hòa muối và đỉnh ống là nước ngọt. Ở trạng thái dừng, nồng độ giảm theo đường thẳng dọc lên ống. Vài năm trước đó Thomas Graham đã đo cách các muối lan ra trong nước, nhưng ông không phát biểu định luật nào.
:::

::: note {for=history}
Pierre-Simon Laplace viết phương trình $\nabla^2 V = 0$ cho thế hấp dẫn vào những năm 1780. Ông dùng nó để nghiên cứu lực hút của các khối phỏng cầu và hình dạng các hành tinh. Euler đã gặp cùng phương trình này vào những năm 1750, cho dòng chất lưu có thế vận tốc. Laplace cho rằng nó đúng ở mọi nơi, cả bên trong vật chất.
:::

::: note {for=history}
Năm 1813 Siméon Denis Poisson chứng tỏ rằng bên trong vật chất, thế tuân theo $\nabla^2 V = -4\pi G\rho$, nên phương trình Laplace chỉ đúng ở nơi không có khối lượng. Cùng dạng ấy với $\rho/\varepsilon_0$ mô tả thế điện, mà Poisson cũng nghiên cứu. Các phương trình có nguồn ở vế phải ngày nay mang tên ông.
:::

::: note {for=history}
Năm 1902 Jacques Hadamard đặt câu hỏi bài toán nào của phương trình đạo hàm riêng có ý nghĩa vật lí [@hadamard1902]. Dữ kiện đo được không bao giờ chính xác. Vì vậy bài toán có đáp số nhảy vọt khi dữ kiện thay đổi một chút thì không thể mô tả một hệ vật lí. Ông đòi dữ kiện phải xác định duy nhất một đáp số. Ông chỉ ra bài toán Cauchy, với giá trị và độ dốc cho trên một đường. Bài toán này hợp với phương trình sóng nhưng không hợp với phương trình Laplace. Trong các bài giảng ở Yale năm 1923, ông nhấn mạnh yêu cầu thứ ba của @sec:pde-conditions, rằng đáp số thay đổi ít khi dữ kiện thay đổi ít.
:::

::: note {for=history}
James David Forbes chôn các nhiệt kế sâu 3, 6, 12 và 24 bộ Pháp vào đá ở Edinburgh năm 1837 và đọc chúng trong năm năm. William Thomson, về sau là Lord Kelvin, khớp sóng theo năm của @eq:pde-thermal-wave với các số đọc ấy năm 1860. Sự giảm biên độ và độ trễ cho ông hai giá trị hệ số khuếch tán của đá, như @fig:pde-ground-fit làm cho Lincoln. Sau đó ông dùng cùng phương trình ấy cho sự nguội đi của cả Trái Đất. Từ việc nhiệt độ tăng theo độ sâu, ông ước tính tuổi Trái Đất khoảng một trăm triệu năm. Nhiệt từ phóng xạ và sự đối lưu chậm của lớp phủ, cả hai đều chưa được biết tới thời ông, cho phép Trái Đất có tuổi 4,5 tỉ năm.
:::

::: note {for=history}
Lewis Fry Richardson đặt phương trình Laplace và các phương trình đàn hồi lên lưới năm 1911 [@richardson1911]. Ông tính ứng suất trong một con đập xây bằng các lượt quét như ở @sec:pde-grids. Những người làm các phép tính được trả tiền theo số điểm. Về sau ông dự báo sáu giờ thời tiết của ngày 20 tháng 5 năm 1910 bằng tay trên một lưới. Các phép tính mất của ông khoảng sáu tuần, trong lúc ông phục vụ trong một đơn vị cứu thương ở Pháp. Richard Courant, Kurt Friedrichs và Hans Lewy dùng phương trình sai phân năm 1928 để chứng minh rằng các phương trình của vật lí có nghiệm [@courant1928]. Điều kiện của họ về bước thời gian trở thành quy tắc mà mọi chương trình hiện cho sóng phải tuân theo.
:::

## Đi tiếp đến đâu

Chương này viết ra các phương trình của khuếch tán, sóng và trạng thái dừng, và hỏi dữ kiện nào xác định đáp số của chúng. Sau đó nó theo dõi một lượng thả tại một điểm và sóng nhiệt theo năm đi vào lòng đất, rồi đặt các phương trình lên lưới. Chương 7 giải phương trình truyền nhiệt và phương trình sóng trong hộp bằng phép tách biến. Chương 11 dựng nghiệm của chúng từ hàm Green, và hàm Gauss lan rộng là hàm Green đầu tiên. Ở T1, cùng phương trình ấy mô tả nhiệt trong tường và trong lòng Trái Đất. Bước ngẫu nhiên gồm những bước nhỏ cho $\sigma^2 = 2Dt$, định luật của chuyển động Brown mà Einstein tìm ra năm 1905. Phương trình sóng trở lại ở M2 cho dây, không khí và nước. Ở E1 các phương trình Maxwell cho ra nó đối với ánh sáng, với tốc độ $1/\sqrt{\mu_0\varepsilon_0}$. Phương trình Schrödinger của Q1 trông giống phương trình khuếch tán với hệ số khuếch tán ảo, và các bó sóng của nó cũng lan rộng.

## Dữ liệu

Các hệ số khuếch tán của @fig:pde-diffusivities là giá trị đã làm tròn gần nhiệt độ phòng, lấy từ sổ tay tra cứu. Đồng có $k = \qty{401}{W/(m.K)}$, $\rho = \qty{8960}{kg/m^3}$ và $c_p = \qty{385}{J/(kg.K)}$, nên $D = \qty{1.16e-4}{m^2/s}$. Nước ở \qty{20}{°C} có \qty{1.43e-7}{m^2/s}, đường trong nước \qty{5.2e-10}{m^2/s} và oxy trong nước \qty{2.1e-9}{m^2/s}. Giọt ở phần mở đầu là mô hình với $\sigma_0 = \qty{1.0}{mm}$ và $D = \qty{4.0e-10}{m^2/s}$, điển hình cho một chất màu phân tử nhỏ trong gel, không phải phép đo. Điểm nóng trên thanh đồng là mô hình với trạng thái ban đầu hình Gauss. Dây guitar là dây E bằng thép trơn \qty{0.254}{mm}, ở cao độ chuẩn \qty{329.63}{Hz} trên chiều dài dây \qty{0.648}{m}. Không khí là không khí khô ở \qty{20}{°C} và một atmôtphe, với $\gamma = 1{,}400$ và $\rho_0 = \qty{1.204}{kg/m^3}$.

Nhiệt độ đất của @fig:pde-ground là sản phẩm theo giờ của Mạng Trạm Khí hậu Tham chiếu Hoa Kỳ cho trạm Lincoln 11 SW năm 2024 [@diamond2013], trong bộ dữ liệu uscrn-soil. Bản trích giữ 8778 giờ có đủ cả năm độ sâu, mỗi giá trị là trung bình của các đầu đo ở độ sâu đó, không làm trơn. Các phép khớp theo năm dùng cả 8778 giờ, còn sóng theo ngày của @exr:pde-daily-wave dùng các giờ từ 1 tháng 6 tới 31 tháng 8. Các số đọc của bài thực hành ở @sec:pde-dye-lab là số đọc mô phỏng, với $\sigma_0 = \qty{1.0}{mm}$ và $D = \qty{4.0e-10}{m^2/s}$. Chúng có \qty{3}{\%} nhiễu và sai số \qty{1.5}{\%} về tỉ lệ của mỗi ảnh. Thuốc nhuộm thật trong gel thật có thể khác tới hai lần, tuỳ loại gel và nhiệt độ phòng.

## Các sách khác

Boas [@boas2006, Chương 13] suy ra phương trình truyền nhiệt và phương trình sóng trong vài dòng, ở mức của chương này, và giải chúng bằng phép tách biến. Riley, Hobson và Bence [@riley2006, Chương 20] suy ra các phương trình của vật lí từ định luật bảo toàn và định luật Newton. Họ trình bày nghiệm d'Alembert và các loại phương trình. Arfken, Weber và Harris [@arfken2013, Chương 9] liệt kê các phương trình của vật lí, và phân loại chúng theo kiểu và theo dữ kiện biên mà chúng cần. math3:N9 cho các chứng minh.
