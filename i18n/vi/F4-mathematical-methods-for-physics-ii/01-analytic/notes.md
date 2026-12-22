---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/notes.md
source_hash: "2e11add2"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Hai phương trình giữa các phần của một hàm giải tích xuất hiện lần đầu trong một nghiên cứu về chất lưu. Jean le Rond d'Alembert, trong tiểu luận về lực cản của chất lưu năm 1752 [@dalembert1752], viết các thành phần của vận tốc của một dòng chảy phẳng như hai hàm và tìm ra hai điều kiện giữa các đạo hàm riêng của chúng mà một dòng chảy dừng không có xoáy và không có nguồn phải thỏa mãn. Bernhard Riemann biến các phương trình này thành nền tảng của một lí thuyết hàm trong luận án tiến sĩ của ông tại Göttingen năm 1851 [@riemann1851]. Ông định nghĩa một hàm của một biến phức bằng đòi hỏi rằng đạo hàm của nó không phụ thuộc vào hướng, suy ra hai điều kiện từ đó, và chỉ ra rằng khi đó phần thực và phần ảo thỏa mãn phương trình Laplace và rằng một hàm như vậy ánh xạ các hình nhỏ thành các hình đồng dạng.
:::

::: note {for=history}
Cùng tiểu luận đó của d'Alembert [@dalembert1752] tìm ra rằng một vật trong một dòng chảy lí tưởng dừng không chịu lực cản nào, một kết quả trái với mọi thí nghiệm và được biết đến như nghịch lí của ông; lời giải chỉ đến cùng với lớp mỏng sát thành nơi độ nhớt tác dụng. Nikolai Joukowski, năm 1910 [@joukowsky1910], dùng ánh xạ $z + a^2/z$ của @sec:anf-conformal để vẽ các biên dạng cánh từ các đường tròn, sao cho dòng chảy qua một cánh, và lực nâng của nó, suy ra từ dòng chảy qua một hình trụ có lưu số.
:::

## Đi tiếp đến đâu

Chương 2 lấy tích phân các hàm giải tích dọc theo các đường cong khép kín và biến kết quả thành một cách tính các tích phân thực và các đáp ứng của các hệ được kích thích. Ngoài tập này, thế phức quay lại cho trường của các vật dẫn trong E4 Điện động lực học và cho các dòng chảy lí tưởng của M5 Cơ học chất lưu, và các hàm giải tích của năng lượng mang bài toán tán xạ của Q2 Cơ học lượng tử.

## Dữ liệu

Chương này không dùng bộ dữ liệu nào. Hằng số $\varepsilon_0$ là giá trị CODATA 2022 của `constants.yaml`. Các số đọc của @lab:anf-graphite-potential là số đọc mô phỏng, tính từ mô hình nêu trong bài thực hành.

## Các sách khác

Needham [@needham1997, Chapters 2, 4 and 12] vẽ các hàm phức như các ánh xạ, đọc đạo hàm như một phép quay và một phép giãn, và dựng các đường sức của vật lí từ cùng các hình đó. Boas [@boas2006, Chapter 14] cho các phương trình Cauchy-Riemann, các hàm điều hòa và các ánh xạ bảo giác với nhiều bài toán ngắn. Riley, Hobson và Bence [@riley2006, Chapters 24 and 25] xét các hàm phức rồi đến cách dùng chúng cho các thế. Arfken, Weber và Harris [@arfken2013, Chapter 11] cho lí thuyết ở mức một khóa học sau đại học. Stone và Goldbart [@stone2009] gắn giải tích phức với các bài toán của vật lí theo cách nhìn của một nhà vật lí về các chứng minh. Kundu, Cohen và Dowling [@kundu2016, Chapter 7] dùng thế phức cho các dòng chảy lí tưởng của nửa sau chương này.
