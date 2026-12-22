---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/04-delta/notes.md
source_hash: "13c322b8"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Paul Dirac đưa ra hàm delta năm 1927, trong bài báo về ý nghĩa của cơ học lượng tử mới [@dirac1927]. Ông cần phép chuyển giữa hai tập trạng thái liên tục hoạt động giống như phép tổng với tập rời rạc. Vì thế ông viết hàm $\delta(x)$ bằng không khi $x \ne 0$ và có tích phân bằng $1$. Ông nói thẳng rằng không hàm thông thường nào hành xử như vậy, và dùng nó như cách viết tắt cho giới hạn của các hàm hẹp. Cuốn sách năm 1930 của ông [@dirac1930] biến nó thành công cụ làm việc của vật lí.
:::

::: note {for=history}
Ý tưởng này có trước cái tên. Từ thời phương trình Poisson, các nhà vật lí đã viết điện tích điểm như giới hạn của quả cầu tích điện nhỏ. Vào thập niên 1890, Heaviside dùng hàm bậc thang đơn vị trong phép tính mạch điện của ông, cùng đạo hàm của nó, một xung. Fourier và Cauchy viết những tích phân tác dụng như hàm delta, dưới dạng giới hạn của một nhân hẹp. Điều Dirac thêm vào là kí hiệu và các quy tắc cho phép tính toán trực tiếp với nó.
:::

::: note {for=history}
Suốt hai mươi năm, các nhà toán học coi hàm delta là một cách lạm dụng có ích. Laurent Schwartz cho nó nghĩa chính xác trong lí thuyết hàm suy rộng của ông [@schwartz1950]. Lí thuyết ấy có các hàm thử, quy tắc $\langle\delta, \varphi\rangle = \varphi(0)$ và đạo hàm theo phép tích phân từng phần của @sec:dlt-distributions. Từ thập niên 1930, Sergei Sobolev đã dùng cùng ý tưởng cho nghiệm yếu của phương trình sóng. Schwartz nhận Huy chương Fields năm 1950 cho công trình này. Sau đó Lighthill [@lighthill1958] viết bản trình bày ngắn cho nhà vật lí và kĩ sư, dựa trên giới hạn của các hàm hẹp, gần như cách chương này làm.
:::

## Đi tiếp đến đâu

Chương 5 đưa biến đổi của hàm delta vào phép biến đổi Laplace, nơi biến đổi của đáp ứng xung trở thành hàm truyền $H(s)$. Chương 11 dựng hàm Green như trường của các nguồn điểm, với @eq:dlt-laplacian là trường hợp đầu tiên. Ngoài tập sách này, hàm delta chuẩn hóa các trạng thái của hạt tự do trong Q2 Cơ học lượng tử. Điện tích điểm của E1 là hàm delta trong mật độ của nó.

## Dữ liệu

Chương này không dùng tập dữ liệu nào. Lực của các cú gõ trong @fig:dlt-opening, @fig:dlt-tap-shapes và @fig:dlt-click là mô hình với các giá trị đã nêu, không phải số đo. Tiếng ngân của chiếc ly trong @fig:dlt-opening cũng vậy. Các số đo của bài thực hành ở @sec:dlt-tap-lab là mô phỏng. Chúng dùng các mode tại \qty{880.4}{Hz} và \qty{2311}{Hz} với thời gian tắt dần \qty{0.40}{s} và \qty{0.15}{s}, và nhiễu $2\,\%$ trên mỗi độ cao.

## Các sách khác

Boas [@boas2006, Chương 8] trình bày hàm delta, các quy tắc của nó và hàm bậc thang, với bài tập ở mức của chương này. Riley, Hobson và Bence [@riley2006, Chương 13] trình bày hàm delta cùng biến đổi Fourier và cách dùng nó cho biến đổi của các tín hiệu không bao giờ dứt. Arfken, Weber và Harris [@arfken2013, Chương 1] cho các dãy hàm hẹp và các quy tắc của @sec:dlt-rules. Bracewell [@bracewell2000] vẽ hàm lược và biến đổi của nó. Griffiths [@griffiths2017, Mục 1.5] suy ra @eq:dlt-laplacian từ định lí divergence như chương này. Lighthill [@lighthill1958] dựng hàm delta và các đạo hàm của nó như giới hạn của các hàm tốt, con đường ngắn nhất từ chương này đến hàm suy rộng. Schwartz [@schwartz1950] là nguồn gốc của lí thuyết, và math3:N7 cho các chứng minh.
