---
title: Ghi chú
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/notes.md
source_hash: "ba3dbe4b"
translator: agent:f1
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Việc khớp một đường thẳng với các số đếm trên trục logarit đã có từ lâu. Clauset, Shalizi và Newman lần ngược nó về công trình của Pareto về sự phân bố của cải vào cuối thế kỉ 19 [@clauset2009]. Họ cũng chỉ ra rằng phương pháp này có thể cho sai số hệ thống lớn trong những điều kiện thường gặp. Năm 2009 họ kiểm tra hai mươi bốn bộ dữ liệu mà người ta cho là theo luật lũy thừa. Với một số bộ, dữ liệu phù hợp với một luật lũy thừa, còn với những bộ khác thì họ loại bỏ nó [@clauset2009].
:::

::: note {for=history}
Beno Gutenberg và Charles Richter làm việc ở phòng thí nghiệm địa chấn của Viện Công nghệ California. Cuốn sách *Seismicity of the Earth* năm 1949 của họ thay cho hai bài báo năm 1941 và 1945 [@gutenberg1949]. Nó vẽ bản đồ các vành đai động đất của thế giới. Nó cũng khớp số trận mỗi năm trong mỗi khoảng một phần mười độ lớn bằng bình phương tối thiểu, theo dạng $\log N = a + b\,(8 - M)$. $N$ của họ đếm từng khoảng một phần mười độ lớn, chứ không đếm mọi trận lớn hơn, và $a$ của họ là logarit của $N$ ở độ lớn 8. Vậy $a$ của họ không phải là $a$ của @eq:pwl-gr.
:::

::: note {for=history}
Lewis Fry Richardson đo độ dài của các bờ biển và biên giới trên đất liền trên bản đồ bằng compa với nhiều độ mở. Độ dài tăng theo một lũy thừa của độ mở khi độ mở nhỏ đi. Dữ liệu được in năm 1961. Benoit Mandelbrot đọc số mũ đó như một số chiều trong một bài báo ngắn năm 1967 [@mandelbrot1967].
:::

## Ứng dụng ngày nay

Các kĩ sư thiết kế nhà và cầu ở một vùng có động đất cần biết tần suất của rung động mạnh trong suốt đời của công trình. Họ khớp định luật Gutenberg-Richter với danh mục của vùng. Từ đó họ tìm tần suất của những trận động đất lớn hơn mọi trận có trong danh mục. Các nhà địa chấn học theo dõi giá trị $b$ theo không gian và thời gian, và họ hỏi vì sao nó khác nhau giữa các vùng. Ngoài địa chấn học, các nhà khoa học khớp luật lũy thừa với kích thước của thành phố, của lũ lụt và của công ti. Những cái bẫy của chương này áp dụng cho tất cả các trường hợp đó.

## Đi tiếp đến đâu

Chương 10 tìm thấy luật lũy thừa trong những nghiệm giữ nguyên hình dạng khi chúng lớn lên. Trong Math 3.0, math3:A1 rút ra phép khớp bằng bình phương tối thiểu, và math3:P2 trình bày độ bất định của một phép khớp.

## Sách khác

Clauset, Shalizi và Newman [@clauset2009] giải thích cách khớp một luật lũy thừa với dữ liệu và cách kiểm tra nó, với nhiều ví dụ. Gutenberg và Richter [@gutenberg1949] cho các bản đồ, các bảng và những phép khớp đầu tiên của định luật trong chương này. Bài báo của Mandelbrot về bờ biển nước Anh [@mandelbrot1967] dài ba trang và chỉ cần đến chương này.
