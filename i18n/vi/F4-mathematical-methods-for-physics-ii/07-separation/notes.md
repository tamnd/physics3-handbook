---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/07-separation/notes.md
source_hash: "e40d9b04"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Dây đàn đến trước. Năm 1747 d'Alembert giải phương trình của nó thành hai hình dạng chạy xa nhau [@dalembert1747]. Năm 1753 Daniel Bernoulli khẳng định rằng mọi chuyển động của dây là tổng các mode của nó. Mỗi mode là một hàm sin dao động với tần số riêng, như trong @eq:sep-string-modes. Ông lập luận từ âm thanh, trong đó tai nghe ra các hoạ âm, và không đưa ra cách nào để tìm các trọng số. Euler phản bác rằng tổng các hàm sin không thể có mọi hình dạng, chẳng hạn cú gảy có góc nhọn, và d'Alembert cũng phản bác. Không ai trong họ thấy rằng góc nhọn của cú gảy là giới hạn của một chuỗi có trọng số giảm theo $1/n^2$, như @eq:sep-pluck cho thấy.
:::

::: note {for=history}
Fourier giải quyết câu hỏi này cho nhiệt. Trong bản báo cáo năm 1807 và cuốn sách năm 1822 [@fourier1822], ông đoán nghiệm của phương trình truyền nhiệt theo dạng @eq:sep-product. Ông thấy mỗi nghiệm nhạt dần theo hàm mũ, rồi cộng chúng lại cho khớp với trạng thái lúc đầu. Ông cho các trọng số bằng những tích phân của @eq:sep-coefficients. Ông xét thanh, vòng, quả cầu và khối lập phương, và khẳng định rằng phân bố nào cũng là tổng các hàm sin. Khẳng định ấy quá rộng. Năm 1829 Dirichlet chứng minh rằng chuỗi hội tụ với phân bố có hữu hạn bước nhảy và chỗ lồi lõm.
:::

::: note {for=history}
Năm 1848 Henry Wilbraham tính các tổng riêng phần của chuỗi của một bước nhảy, và tìm ra phần vọt lố không co lại [@wilbraham1848]. Công trình ấy bị lãng quên. Năm 1899 Gibbs mô tả cùng phần vọt lố ấy [@gibbs1899], trong một lá thư gửi Nature về các đường cong của máy phân tích điều hoà do Michelson chế tạo. Ngày nay nó mang tên ông. @exr:sep-block gặp nó ở hai đầu một thanh nhúng vào nước đá.
:::

::: note {for=history}
Hermann von Helmholtz giải thích âm sắc của một nốt nhạc bằng độ mạnh của các hoạ âm [@helmholtz1885]. Ông tính năng lượng trong từng mode của dây được gảy hay gõ tại một điểm cho trước. Ông chỉ ra vì sao mode có nút tại điểm ấy thì vắng mặt. Ông cũng bàn về chỗ búa đàn piano gõ vào dây, trong khoảng một phần bảy tới một phần chín chiều dài dây. Chỗ ấy làm yếu các hoạ âm thứ bảy và thứ chín vốn nghe chói tai. @exr:sep-struck đi theo lập luận của ông với các con số của một dây guitar.
:::

::: note {for=history}
Tấm ở @sec:sep-plate là bài toán đầu tiên mà Fourier giải bằng chuỗi trong cuốn sách của ông [@fourier1822]. Ông xét một tấm kéo dài vô tận, với đáy giữ nóng và hai cạnh dài giữ lạnh, tức dải dài của chương này. Ông tìm ra chuỗi của @eq:sep-plate và lấy tổng của nó thành hàm arctan của @exr:sep-strip-closed. Vòng nhẫn, mặt cầu và khối lập phương đến sau. Tấm ở trạng thái dừng không cần đến thời gian, và chuỗi của nó có một dạng đóng để đối chiếu.
:::

## Đi tiếp đến đâu

Chương này tách phương trình truyền nhiệt và phương trình sóng trên một đoạn thành các mode, rồi khớp trạng thái lúc đầu bằng chuỗi sin hay chuỗi cosin. Các bước ấy dùng được cho mặt trống, nơi các mode là tích các hàm sin theo hai hướng, như trên tấm phẳng. Chương 8 cho thấy vì sao các mode luôn trực giao: chúng là nghiệm của một bài toán Sturm-Liouville. Trên mặt cầu, cùng phép tách ấy cho các đa thức Legendre và các hàm điều hoà cầu của Chương 9. Trên đĩa tròn, nó cho các hàm Bessel của Chương 10. Ở Q1, các mode của hạt trong hộp chính là các hàm sin của chương này. Các mức năng lượng ở đó tăng theo $n^2$, như các tốc độ trên thanh. Ở T1, mode chậm nhất quyết định thời gian một vật cần để đạt tới nhiệt độ của môi trường xung quanh.

## Dữ liệu

Thanh nhôm có $k = \qty{237}{W/(m.K)}$, $\rho = \qty{2700}{kg/m^3}$ và $c_p = \qty{897}{J/(kg.K)}$, gần nhiệt độ phòng, lấy từ sổ tay CRC [@haynes2016]. Từ đó $D = \qty{9.79e-5}{m^2/s}$. Đồng có $D = \qty{1.16e-4}{m^2/s}$, như ở Chương 6, còn thép có $D = \qty{4.0e-6}{m^2/s}$, một giá trị tròn cho thép không gỉ. Hệ số khuếch tán thật của một hợp kim có thể khác \qty{10}{\%} hoặc hơn. Các số đọc của @fig:sep-opening và của các bài tập tính từ chuỗi trong bài, với lớp xốp hoàn hảo và tiếp xúc hoàn hảo với nước. Dây guitar là dây E bằng thép trơn của Chương 6. Các số đọc của bài thực hành lấy từ mô hình có mất nhiệt, có thêm độ lệch, độ trễ, nhiễu và các bước \qty{0.0625}{°C} của DS18B20, theo tài liệu kĩ thuật của nó [@maxim2019ds18b20]. Độ mất nhiệt $\beta = \qty{9.0e-4}{s^{-1}}$ gần với độ mất nhiệt của một ống xốp dày \qty{2}{cm} quanh một thanh \qty{10}{mm}.

## Các sách khác

Boas [@boas2006, Chương 13] giải phương trình truyền nhiệt và phương trình sóng bằng phép tách biến, theo đúng các bước của chương này, và có nhiều bài giải mẫu. Riley, Hobson và Bence [@riley2006, Chương 21] trình bày phép tách biến trong toạ độ Descartes, toạ độ cực và toạ độ cầu, cùng cách dùng trạng thái dừng cho các đầu không thuần nhất. Arfken, Weber và Harris [@arfken2013, Chương 9] trình bày phép tách biến trong nhiều hệ toạ độ. math3:N9 cho các chứng minh, còn math3:N8 cho sự hội tụ của chuỗi Fourier.
