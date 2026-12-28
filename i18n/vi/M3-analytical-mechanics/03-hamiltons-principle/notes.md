---
title: Ghi chú
source: content/M3-analytical-mechanics/03-hamiltons-principle/notes.md
source_hash: "b4cb3460"
translator: agent:m1ch12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Maupertuis nói về một tác dụng tối thiểu năm 1744, và Euler cùng Lagrange biến ý tưởng ấy thành toán học cho các đường đi có năng lượng cho trước. Hamilton đến với cơ học từ quang học tia. Trong các bài luận năm 1834 và 1835 ông đánh giá mỗi đường đi bằng một hàm duy nhất và cố định cả hai đầu của nó theo thời gian [@hamilton1834; @hamilton1835]. Bài luận thứ hai phát biểu nguyên lí của chương này, rằng tích phân của $K - U$ theo thời gian là dừng, và Jacobi sớm đưa phương pháp của ông đi xa hơn. Cái tên "tác dụng tối thiểu" vẫn ở lại trong nhiều sách, dù nguyên lí chỉ đòi một giá trị dừng.
:::

::: note {for=history}
Feynman, khi là sinh viên của Wheeler ở Princeton, đã tìm một cơ học lượng tử xuất phát từ tác dụng. Dirac đã nhận xét năm 1933 rằng pha của một biên độ lượng tử tỉ lệ với tác dụng chia cho $\hbar$. Feynman xây dựng tổng theo các đường đi trên ý tưởng này trong luận án năm 1942 của ông, và công bố nó năm 1948 [@feynman1948]. Bài giảng của ông về nguyên lí tác dụng tối thiểu, đọc ở Caltech đầu những năm 1960, giải thích đường đi cổ điển bằng các mũi tên của @sec:act-why [@feynman1964, Chương 19].
:::

::: note {for=history}
Verlet dùng quy tắc của @eq:act-leapfrog năm 1967 để theo dõi 864 nguyên tử của một mô hình argon lỏng trên máy tính [@verlet1967]. Quy tắc này đã được dùng trước ông, và nó lan rộng dưới tên ông. Vì sao nó giữ năng lượng tốt như vậy qua những lần chạy dài thì về sau mới rõ. Năm 2001 Marsden và West tổng quan các quy tắc làm một tác dụng rời rạc dừng, trong đó có quy tắc nhảy cóc, và chỉ ra cách xây dựng thêm [@marsden2001].
:::

## Đi tiếp về đâu

Chương này đã thu được phương trình Lagrange từ một phát biểu duy nhất về các đường đi trọn vẹn. Nó thấy rằng đường đi thật là cực tiểu của tác dụng chỉ trước tiêu điểm động học đầu tiên. Nó đưa các liên kết vào tác dụng bằng các nhân tử, và chứng tỏ rằng các hàm Lagrange sai khác nhau một đạo hàm toàn phần cho cùng một chuyển động. Nó tìm các đường đi trên máy tính bằng cách làm một tổng dừng, và kiểm tra nguyên lí trên một cú ném được quay video. Chương 4 gắn mỗi đại lượng bảo toàn với một đối xứng của tác dụng. Chương 9 viết chuyển động bằng các xung lượng, và Chương 12 dùng tác dụng như một hàm của điểm cuối trong phương trình Hamilton-Jacobi. Chương 14 viết tác dụng của một sợi dây và của một trường. Trong cơ học lượng tử tác dụng chia cho $\hbar$ là pha của mỗi đường đi.

## Các sách khác

Taylor [@taylor2005, Chương 6] trình bày phép tính biến phân, và Chương 7 của ông bắt đầu phương trình Lagrange từ nguyên lí Hamilton. Landau và Lifshitz [@landau1976, Mục 2] mở đầu cơ học bằng nguyên lí này trong hai trang. Feynman [@feynman1964, Chương 19] có một bài giảng về nó, với cú ném và ánh sáng của chương này. Gray và Taylor [@gray2007] xem xét cẩn thận các trường hợp tác dụng không tối thiểu, và đưa ra quy tắc cho tiêu điểm động học. Goldstein, Poole và Safko [@goldstein2002classical, Chương 2] suy ra nguyên lí và các liên kết của nó bằng ngôn ngữ biến phân. Hairer, Lubich và Wanner [@hairer2003] giải thích vì sao quy tắc nhảy cóc giữ năng lượng qua những lần chạy dài, và Marsden và West [@marsden2001] xây dựng các quy tắc như vậy từ một tác dụng rời rạc.
