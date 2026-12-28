---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/13-variations/notes.md
source_hash: "39ea56df"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Heron ở Alexandria đã biết rằng tia sáng phản xạ trên gương phẳng đi theo đường ngắn nhất giữa hai điểm mà nó nối. Năm 1637 Descartes công bố định luật sin cho khúc xạ, nhưng lập luận của ông cần ánh sáng đi trong nước nhanh hơn trong không khí. Fermat không tin điều đó. Năm 1662 ông cho rằng ánh sáng đi chậm hơn trong môi trường đặc hơn, tìm đường đi mất ít thời gian nhất, và thu được đúng định luật sin ấy [@fermat1891]. Những người theo Descartes phản bác rằng ánh sáng không thể biết trước đường nào nhanh nhất. Chuyện tốc độ chỉ ngã ngũ vào năm 1850, khi Foucault, và độc lập với ông là Fizeau, đo ánh sáng trong nước và thấy nó chậm hơn, đúng như Fermat nói.
:::

::: note {for=history}
Huygens tìm ra đường đẳng thời trước tiên. Năm 1659 ông chứng minh rằng một vật trượt trên đường cycloid lộn ngược sẽ tới điểm thấp nhất sau cùng một thời gian, dù xuất phát từ đâu. Ông cũng chứng minh rằng một sợi dây tháo ra khỏi hai má có dạng đường cycloid sẽ làm quả nặng dao động trên một đường cycloid cùng cỡ. Ông làm đồng hồ theo ý tưởng này và công bố toàn bộ năm 1673 [@huygens1986]. Trên biển, các đồng hồ ấy không chạy đủ đúng. Ma sát ở hai má và sự chòng chành của con tàu ảnh hưởng nhiều hơn hình dạng của dao động. Phần toán học thì sống lâu hơn những chiếc đồng hồ: từ hai má ra đời lí thuyết đường túc bế của ông, tức những đường cong mà sợi dây tháo ra từ đó.
:::

::: note {for=history}
Johann Bernoulli công bố bài toán thách đố vào tháng 6 năm 1696 [@bernoulli1696] và cho các nhà toán học thời hạn đến cuối năm, sau đó gia hạn đến lễ Phục sinh. Lời giải đến từ anh trai ông là Jacob, từ Leibniz, L'Hôpital và Tschirnhaus, và từ Newton, người có lời giải được in ở London mà không ghi tên. Người ta kể rằng Bernoulli nhận ra tác giả "như nhận ra con sư tử qua dấu móng vuốt". Lời giải của chính Johann chia quãng rơi thành nhiều lớp mỏng và cho hạt bẻ hướng từ lớp này sang lớp kia như ánh sáng, theo định luật khúc xạ ánh sáng [@bernoulli1697]. Lời giải của Jacob chậm hơn và tổng quát hơn, và nó là khởi đầu của phương pháp trong chương này.
:::

::: note {for=history}
Euler gom nhiều bài toán của anh em Bernoulli thành một phương pháp trong cuốn sách năm 1744 của ông [@euler1744]. Ông thay đổi đường cong tại từng tung độ một và tìm ra phương trình mà mọi đường cong tốt nhất đều thỏa mãn. Năm 1755, Lagrange, khi ấy mười chín tuổi và đang ở Turin, viết thư cho Euler đề xuất một cách hay hơn. Đó là thay đổi cả đường cong cùng lúc rồi tích phân từng phần, như @sec:var-euler-lagrange làm. Ông công bố cách này năm 1762 [@lagrange1762]. Euler lập tức dùng phương pháp của Lagrange, bỏ cách của mình, và đặt tên cho môn học là phép tính biến phân.
:::

::: note {for=history}
Năm 1786 Legendre đặt câu hỏi làm sao phân biệt cực tiểu với cực đại, và tìm ra điều kiện về $\partial^2F/\partial y'^2$ mang tên ông [@legendre1788]. Ông cho rằng điều kiện ấy là đủ. Năm 1837 Jacobi chứng minh rằng không phải vậy. Một đường đi dài có thể không là cực tiểu dù điều kiện Legendre đúng ở mọi chỗ, như cung vòng lớn đi theo đường dài trên mặt cầu. Phép thử đầy đủ do Weierstrass ở Berlin đưa ra vào những năm 1870, và ông cũng đặt cả môn học lên một nền móng chặt chẽ.
:::

::: note {for=history}
Galileo cho rằng sợi xích treo gần như là một parabol [@galileo1638]. Joachim Jungius đo đạc và chỉ ra rằng không phải vậy, trong một công trình in năm 1669, sau khi ông mất. Năm 1690 Jacob Bernoulli đặt câu hỏi về hình dạng thật của nó. Leibniz, Huygens và Johann Bernoulli trả lời ngay năm sau, cả ba đều tìm ra đường dây xích. Bài toán đẳng chu thì cổ hơn nhiều. Truyền thuyết kể rằng nàng Dido được ban cho phần đất mà một tấm da bò bao quanh được, và nàng cắt tấm da thành một dải thật mảnh. Chứng minh rằng đường tròn là tốt nhất phải đợi tới thế kỉ mười chín.
:::

::: note {for=history}
William Rowan Hamilton, ở Dublin, lúc đầu nghiên cứu các hệ tia sáng. Từ năm 1827 ông chỉ ra rằng chỉ một hàm của hai đầu tia, là thời gian ánh sáng đi giữa chúng, chứa toàn bộ quang hình học. Năm 1834 ông đem cùng phương pháp ấy sang các vật hút lẫn nhau [@hamilton1834]. Một năm sau, bài luận thứ hai của ông nêu nguyên lí của @sec:var-action: chuyển động làm tích phân của $T - V$ dừng. Sự tương tự giữa ánh sáng và cơ học trong @sec:var-action là của ông.
:::

## Đi tiếp đến đâu

Cũng phương pháp này tìm ra đường đi của ánh sáng qua nước và không khí ở @sec:var-fermat, và chuyển động của con lắc từ tác dụng ở @sec:var-action. M3 xây dựng cả cơ học trên nguyên lí tác dụng dừng. Trên một mặt cong, các đường ngắn nhất là đường trắc địa, như các vòng lớn trên quả địa cầu. Trong thuyết tương đối rộng, vật rơi tự do đi theo một đường trắc địa của không thời gian. Với hai biến độc lập, phiếm hàm của một mặt cho các màng xà phòng căng trên khung bất kì, tức các mặt cực tiểu của @exr:var-soap-film. Họ máng thử của @sec:var-functionals là khởi đầu của một phương pháp số. Ta đưa vài số chưa biết vào một họ đường đi rồi làm phiếm hàm dừng theo các số ấy. Các kĩ sư giải phương trình của vật đàn hồi và của các trường theo cách này với hàng triệu ẩn. Điều khiển tên lửa lên quỹ đạo tốn ít nhiên liệu nhất cũng là bài toán cùng loại, với một ràng buộc tại mỗi thời điểm. Trong cơ học lượng tử, mọi đường đi đều đóng góp, và đường đi dừng có trọng số lớn nhất.

## Dữ liệu

Giá trị $g = \qty{9.81}{m/s^2}$ đúng trong khoảng \qty{0.3}{\%} ở mọi nơi trên Trái Đất. Một quả cầu đặc lăn không trượt có động năng bằng $\tfrac75$ động năng khi trượt ở cùng tốc độ, nên mọi thời gian của nó đều dài hơn $\sqrt{7/5} = 1{,}18$ lần. Quả cầu rỗng, hoặc quả cầu lăn trên hai thanh ray, còn chậm hơn nữa. Lon nước ngọt là loại lon thông dụng \qty{330}{ml}, đường kính \qty{6.6}{cm}. Nước xà phòng có sức căng mặt ngoài khoảng \qty{0.025}{N/m} đến \qty{0.03}{N/m}, so với \qty{0.072}{N/m} của nước sạch ở nhiệt độ phòng. Đường dây điện có khoảng cột \qty{200}{m} và độ võng \qty{4.0}{m} là cỡ thường gặp. Những ngày nóng, dây điện thật võng nhiều hơn vì dây dài ra. Trong một thí nghiệm cẩn thận, các viên bi được bấm giờ trên những máng nhiều hình dạng và về đích đúng theo thứ tự thời gian đã tính [@deshmukh2017]. Đường cycloid về đầu.

Với ánh sáng nhìn thấy, không khí khô ở \qty{0}{°C} và \qty{101.3}{kPa} có $n - 1 = 2{,}93\times 10^{-4}$, và $n - 1$ tỉ lệ với khối lượng riêng; nước có $n = 1{,}333$. Trên mặt đường dưới nắng gắt, lớp không khí sát nhựa đường có thể nóng hơn không khí ngang đầu người \qty{20}{°C}. Ống xốp bọc ống nước \qty{22}{mm} được bán thành đoạn dài từ \qty{1}{m} đến \qty{2}{m}, có sẵn khe xẻ dọc. Viên bi thủy tinh \qty{16}{mm} nặng khoảng \qty{5.4}{g}. Âm thanh đi hết \qty{80}{cm} của máng trong khoảng \qty{2.3}{ms}, nhỏ so với độ tản của cuộc đua thả bằng tay.

## Các sách khác

Boas [@boas2006, Chương 9] trình bày phương trình Euler-Lagrange, các tích phân đầu, đường đoản thời, đường dây xích và các nhân tử trong một chương ngắn có nhiều bài tập. Riley, Hobson và Bence [@riley2006, Chương 22] bổ sung phương pháp hàm thử và các bài toán trị riêng Sturm-Liouville. Arfken, Weber và Harris [@arfken2013, Chương 22] xét trường hợp có nhiều biến phụ thuộc và nhiều biến độc lập. Stone và Goldbart [@stone2009, Chương 1] mở đầu cuốn sách bằng phép tính biến phân và đi xa hơn, tới biến phân bậc hai và vai trò của các số hạng biên. Gelfand và Fomin [@gelfand1963] là giáo trình ngắn kinh điển, từ biến phân bậc nhất đến điều kiện Jacobi. math3:N17 cho các chứng minh.
