---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/12-tensors/notes.md
source_hash: "1be02d8e"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Euler đã nghiên cứu chuyển động quay của vật rắn trong cuốn sách năm 1765 của ông [@euler1765]. Ông đặt tên cho mômen quán tính, và chứng minh rằng mọi vật, dù có hình dạng bất thường đến đâu, đều có ba trục vuông góc với nhau đi qua khối tâm mà vật có thể quay tự do quanh chúng, với mômen động lượng cùng phương với trục quay. Đó là các trục chính của @sec:tns-inertia. Euler viết mômen quán tính đối với mọi trục khác qua ba mômen quán tính và ba tích quán tính trong một hệ quy chiếu cố định, tức chín con số của tenxơ quán tính, từ rất lâu trước khi có ai gọi một bảng như thế là tenxơ.
:::

::: note {for=history}
Cauchy là người tìm ra tenxơ ứng suất. Năm 1822, ông trình bày trước Viện Hàn lâm Khoa học Paris rằng lực tác dụng lên một mặt nhỏ đi qua một vật chịu tải phụ thuộc vào độ nghiêng của mặt ấy thông qua sáu con số tại điểm đó, và năm 1827 ông công bố chứng minh bằng tứ diện nhỏ, chính là cái nêm của @sec:tns-stress [@cauchy1827]. Trong cùng bài báo đó, ông tìm ra ba phương chính, trên đó lực chỉ thuần là lực đẩy hoặc lực kéo. Otto Mohr, một kĩ sư đường sắt và cầu, năm 1882 đã biểu diễn ứng suất pháp và ứng suất tiếp trên mọi mặt đi qua một điểm thành một vòng tròn [@mohr1882], và các nhà thiết kế đã dùng vòng tròn của ông suốt một thế kỉ trước khi có máy tính.
:::

::: note {for=history}
Từ tenxơ bắt nguồn từ một từ Latinh nghĩa là kéo căng, và Woldemar Voigt đã cho nó nghĩa ngày nay vào những năm 1890, để chỉ các bảng số mô tả tinh thể bị biến dạng. Ricci và học trò của ông là Levi-Civita xây dựng phép tính cho các bảng như vậy, với các chỉ số thay đổi theo những quy tắc cố định khi đổi tọa độ, và trình bày nó năm 1900 [@ricci1900]. Einstein học phép tính này từ người bạn Marcel Grossmann và dùng nó để viết thuyết tương đối rộng. Năm 1916, ông đề nghị bỏ dấu tổng theo một chỉ số xuất hiện hai lần trong một số hạng [@einstein1916], tức quy ước của @sec:tns-index, và người ta kể rằng ông đã đùa gọi đó là một phát minh lớn trong toán học.
:::

## Đi tiếp đến đâu

Quy tắc của @sec:tns-rotations mở rộng được cho các tenxơ có nhiều chỉ số hơn, mỗi chỉ số ứng với một thừa số $\mathsf{R}$. Biến dạng, tức độ giãn của một vật rắn, là một tenxơ đối xứng giống như ứng suất, và định luật Hooke liên hệ hai tenxơ này qua một tenxơ hạng 4, mà với vật rắn đẳng hướng chỉ còn hai con số. Độ dẫn điện của một tinh thể, độ điện thẩm của một vật liệu làm ánh sáng tách đôi, và mômen tứ cực của một điện tích hay của một hạt nhân đều là các tenxơ hạng 2. Thông lượng động lượng của @sec:tns-rotations, khi cộng thêm áp suất và ma sát trong của chất lưu, chính là ứng suất của một chất lưu chuyển động, đại lượng có mặt trong các phương trình của dòng chảy. Trong thuyết tương đối, không gian và thời gian hợp nhất, năng lượng và động lượng của vật chất và ánh sáng trở thành một tenxơ đối xứng duy nhất trong bốn chiều; tenxơ ứng suất Maxwell mang động lượng của điện trường và từ trường.

## Dữ liệu

Chiếc điện thoại ở phần mở đầu và trong @ex:tns-phone có kích thước \qty{147.6}{mm} nhân \qty{71.6}{mm} nhân \qty{7.8}{mm} và nặng \qty{171}{g}, cỡ một chiếc điện thoại phổ biến của những năm 2020. Pin, màn hình và khung máy không phân bố khối lượng đều, nên các mômen quán tính thật của nó khác với của một hộp đồng chất vài phần trăm; hãy đo chu kì chiếc điện thoại của chính bạn để xem khác bao nhiêu. Vĩ độ của Hà Nội là $21{,}0^\circ$ bắc, bán kính Trái Đất là \qty{6371}{km}, và vận tốc góc của nó là \qty{7.292e-5}{rad/s}, tức một vòng trong một ngày sao. Khối lượng riêng của không khí, \qty{1.20}{kg/m^3}, là giá trị gần mực nước biển ở \qty{20}{°C}. Máy bay nhỏ có giới hạn gió ngang khoảng \qty{6}{m/s} đến \qty{9}{m/s}, ghi trong sổ tay hướng dẫn của chúng. Gỗ dẻ gai có khối lượng riêng khoảng \qty{680}{kg/m^3}, tuy con số này thay đổi theo từng loại gỗ. Bê tông có cường độ \qty{30}{MPa} là mác thông dụng trong xây dựng; khi bị kéo, nó vỡ ở khoảng một phần mười giá trị đó. Cái lon trong @ex:tns-can là một lon nước ngọt \qty{330}{ml} thông thường; thành lon dày \qty{0.10}{mm} ở thân, dày hơn ở hai đầu, và áp suất khí trong lon cao hơn áp suất khí quyển từ \qty{200}{kPa} đến \qty{400}{kPa}, cao hơn nữa khi lon ấm. Bu lông trong @ex:tns-bolt là loại bu lông cấp bền 8.8, có ứng suất thử gần \qty{600}{MPa}. Đồng mềm bị phá hủy ở khoảng \qty{220}{MPa}, và ống trong @exr:tns-pipe là một cỡ ống nước bằng đồng thông dụng.

## Các sách khác

Boas [@boas2006, Chương 10] giới thiệu tenxơ Descartes thông qua phép quay, cùng với tenxơ quán tính và kí hiệu hoán vị. Riley, Hobson và Bence [@riley2006, Chương 26] trình bày các quy tắc của kí hiệu chỉ số, phép thử để nhận biết một tenxơ, và các tenxơ ứng suất và biến dạng. Arfken, Weber và Harris [@arfken2013, Chương 4] xét cả tenxơ trong hệ tọa độ tổng quát. Feynman [@feynman1964, Chương 31] đưa người đọc đi một vòng ngắn qua các tenxơ trong vật lí, từ độ phân cực của một tinh thể đến tenxơ quán tính và tenxơ ứng suất. Landau và Lifshitz [@landau1976] cùng Morin [@morin2008] trình bày vật rắn bằng tenxơ quán tính, còn Kleppner và Kolenkow [@kleppner2014] xét mômen động lượng của một vật quay lệch trục. Kundu, Cohen và Dowling [@kundu2016, Chương 2] dùng tenxơ Descartes cho ứng suất trong chất lưu. math3:A2 và math3:A1 cho phần đại số đằng sau các tenxơ.
