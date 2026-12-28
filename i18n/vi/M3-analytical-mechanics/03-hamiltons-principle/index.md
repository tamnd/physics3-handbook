---
title: Nguyên lí Hamilton
source: content/M3-analytical-mechanics/03-hamiltons-principle/index.md
source_hash: "7ad64e22"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:act-opening {fig=m3-03-opening width=1}
Một quả bóng được ném từ tay này sang tay kia, tính toán chứ không quay phim. Cung đậm là đường đi thật, đi hết \qty{4.0}{m} trong \qty{1.0}{s}. Các đường cong xám là những đường đi khác giữa cùng hai bàn tay, tại cùng hai thời điểm. Mỗi đường đi có tác dụng riêng của nó, và đường đi thật làm tác dụng dừng.
:::

Hãy ném một quả bóng cho một người bạn đứng cách bốn mét. Nó rời tay bạn, lên cao hơn một mét một chút, và rơi vào tay người kia sau một giây. Trong tất cả các đường cong trong không khí giữa hai bàn tay, quả bóng đi theo một đường (@fig:act-opening). Chương 2 tìm ra đường cong đó từ phương trình Lagrange, vốn cho quả bóng biết phải làm gì ở từng thời điểm. Chương này đặt một câu hỏi khác về cùng cú ném ấy.

Hãy gán cho mỗi đường cong một con số: tích phân của $K - U$ dọc theo nó, từ lúc ném đến lúc bắt. Một đường cong lên cao hơn có nhiều thế năng hơn, và nó cần tốc độ lớn hơn để đến kịp. Một đường cong thấp hơn giữ quả bóng ở dưới nhưng chậm. Đường cong thật có một con số đặc biệt không?

Có, và Hamilton đã nói điều đó vào năm 1834 và 1835. Đường đi thật làm cho tích phân này, tức tác dụng, có giá trị dừng. Uốn đường đi một chút mà giữ nguyên hai đầu, thì tác dụng không đổi ở bậc nhất theo độ uốn. Phương trình Lagrange suy ra từ một phát biểu duy nhất này, trong mọi hệ tọa độ. Phát biểu ấy nhìn cả đường đi cùng một lúc, chứ không nhìn từng thời điểm.

Chương này tính tác dụng của một cú ném và của các đường đi gần nó, rồi phát biểu nguyên lí. Nó suy ra phương trình Lagrange từ nguyên lí bằng phép tính biến phân của F4, Chương 13. Sau đó nó cho thấy tác dụng không phải lúc nào cũng cực tiểu. Đường đi của một dao động tử kéo dài hơn nửa chu kì nằm ở một điểm yên ngựa. Nó hỏi vì sao tự nhiên theo một quy tắc về cả đường đi, với thời gian ngắn nhất của ánh sáng làm mẫu và cơ học lượng tử làm lí do. Các mục sau thêm liên kết, tìm đường đi trên máy tính bằng cách làm một tổng dừng, và quay phim một quả bóng được ném.

Chương này dùng hàm Lagrange và phương trình Lagrange của Chương 2 (@sec:lag-from-dalembert) và chuyển động của vật ném của M1, Chương 2 (@eq:projectile-position). Nó cũng dùng dao động tử của M2, Chương 1 (@eq:sho), và nguyên lí thời gian ngắn nhất của E3, Chương 2 (@sec:rfr-least-time).

## Mục tiêu

Sau chương này bạn có thể:

- tính tác dụng của một đường đi thử, và thấy rằng đường đi thật làm nó dừng;
- phát biểu nguyên lí Hamilton, và suy ra phương trình Lagrange từ nó bằng phép tính biến phân;
- nói khi nào tác dụng cực tiểu và khi nào nó chỉ dừng, với một dao động tử quá nửa chu kì;
- thêm liên kết vào nguyên lí Hamilton bằng nhân tử, và thấy rằng hai hàm Lagrange sai khác nhau một đạo hàm toàn phần cho cùng một chuyển động;
- tìm một đường đi trên máy tính bằng cách làm một tác dụng rời rạc dừng;
- quay phim một quả bóng được ném, và tính tác dụng của đường đi của nó và của các đường đi gần nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng phương trình Lagrange, chuyển động của vật ném, dao động tử và vài tích phân. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại @sec:lag-recipe, M1, Chương 2 (@eq:projectile-position) hoặc M2, Chương 1 (@eq:sho), hoặc phần về tích phân của F3, Chương 3.

::: check chk:act-ready
1. Tìm $\int_0^T t(T - t)\,\mathrm{d}t$ và $\int_0^T (T - 2t)^2\,\mathrm{d}t$.
2. Một quả bóng được ném thẳng lên và được bắt lại ở cùng độ cao sau \qty{1.0}{s}. Dùng @eq:projectile-position để tìm tốc độ ban đầu và độ cao lớn nhất của nó.
3. Tìm $\int_0^T \sin^2(\pi t/T)\,\mathrm{d}t$ và $\int_0^T \cos^2(\pi t/T)\,\mathrm{d}t$.
4. Viết hàm Lagrange của một vật khối lượng $m$ gắn vào lò xo độ cứng $k$, và rút ra phương trình chuyển động của nó từ @eq:lag-euler-lagrange.
5. Một dao động tử có chu kì \qty{2.0}{s} bắt đầu tại $x = 0$ với tốc độ $v_0$. Khi nào nó lại ở $x = 0$? Câu trả lời có phụ thuộc vào $v_0$ không?
:::

## Dự đoán

::: figure fig:act-predict {fig=m3-03-predict width=0.7}
Ba đường đi của một quả bóng giữa hai bàn tay cách nhau \qty{4.0}{m}, mỗi đường mất \qty{1.0}{s}. Đó là một đường thẳng với tốc độ không đổi, một cung thấp lên cao \qty{0.61}{m} và một cung cao lên cao \qty{2.45}{m}.
:::

Trước khi đọc tiếp, hãy nhìn @fig:act-predict. Mỗi đường đi đưa quả bóng từ tay này sang tay kia trong cùng một giây. Hãy cộng $K - U$ dọc theo mỗi đường, từ lúc ném đến lúc bắt. Đường nào trong ba đường có tổng nhỏ nhất: đường thẳng, vốn ngắn nhất, hay một trong hai cung? Hãy ghi lại dự đoán của bạn và một lí do. @sec:act-action trả lời câu hỏi này.
