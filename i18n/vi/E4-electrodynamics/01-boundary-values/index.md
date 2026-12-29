---
title: Bài toán biên
source: content/E4-electrodynamics/01-boundary-values/index.md
source_hash: "7ced69c8"
translator: agent
reviewed_by: ""
---

Đổ một lớp nước máy dày một xentimét vào khay nhựa, lót hai đầu ngắn của khay bằng giấy nhôm nhà bếp, rồi đặt một hiệu điện thế xoay chiều nhỏ giữa hai lá nhôm. Dòng điện chạy qua nước, và thế giảm đều từ đầu này sang đầu kia, khoảng \qty{2.8}{V/m} cho mỗi vôn đặt vào một khay dài \qty{36}{cm}. Bây giờ dựng một lon đồ hộp đứng thẳng ở giữa khay. Các đường đẳng thế uốn quanh lon, và ngay sát mặt trước của lon điện trường lớn gấp đôi điện trường ở xa. Một lon cỡ \qty{10}{mm} cũng cho đúng thừa số 2 như một lon cỡ \qty{73}{mm}. Quấn băng dính quanh lon, hoặc thay lon bằng một chai nhựa, thì thừa số 2 chuyển sang hai bên sườn (@fig:bnd-opening). Vì sao riêng hình dạng đã quyết định thừa số đó, và làm sao ta chắc rằng hình ảnh tính được chính là hình ảnh mà nước tạo ra?

::: figure fig:bnd-opening {fig=e4-01-opening width=1}
Một vật tròn trong khay, nhìn từ trên xuống, đặt trong điện trường $E_0$ hướng từ trái sang phải. Các đường đẳng thế màu xám, các đường dòng điện màu đậm, và điện trường ở mặt vật được ghi theo đơn vị $E_0$. (a) Lon để trần, dẫn điện tốt hơn nước rất nhiều: các đường đẳng thế dồn sát ở mặt trước và mặt sau, điện trường ở đó bằng $2E_0$, còn ở hai bên sườn bằng không. (b) Lon quấn băng dính hoặc chai nhựa, không cho dòng điện đi qua: các đường dòng dồn sát khi vòng qua hai bên sườn, nơi điện trường bằng $2E_0$, và không đường nào tới mặt trước.
:::

Câu trả lời có hai phần. Phần thứ nhất là một định lí. Trong miền không có điện tích tự do, thế tuân theo phương trình Laplace, và thế trên biên, hoặc điện tích trên mỗi vật dẫn, xác định thế ở mọi điểm bên trong. Vậy bất kì thế nào thoả mãn các điều kiện, dù tìm ra bằng cách nào, cũng chính là thế cần tìm. Phần thứ hai là một bộ công cụ để tìm ra một thế như vậy: vài điện tích đặt ngoài miền sao cho biên có đúng giá trị, hoặc một tổng các nghiệm có dạng đơn giản, hoặc một lưới trên máy tính. Với một hình trụ dài trong điện trường đều, đáp số chỉ gồm hai số hạng, và thừa số 2 rút ra từ chúng mà không chứa độ dài nào, vì bài toán chỉ có một độ dài là bán kính.

Chương này chứng minh hai định lí duy nhất của tĩnh điện học, và rút ra từ chúng lí do không trường tĩnh nào giữ được một điện tích ở cân bằng bền (@sec:bnd-uniqueness). Sau đó chương tìm trường bằng phương pháp ảnh điện, ở một góc và gần một quả cầu nối đất, cô lập hoặc tích điện (@sec:bnd-images), rồi gần các dây dẫn và hình trụ, từ đó có điện dung của một cặp dây và điện trường dưới đường dây tải điện (@sec:bnd-lines). Phương pháp tách biến cho trường trong một hộp và cho biết trường tắt nhanh thế nào trong một khe hay một ống, lí do một lỗ nhỏ trên hộp kim loại hầu như không để trường lọt vào (@sec:bnd-slots). Quả cầu trong điện trường đều cho thừa số 3 và điện tích của Trái Đất (@sec:bnd-spheres), còn hình trụ cho thừa số 2 của khay nước (@sec:bnd-cylinders). Tiếp đó một lưới trên máy tính đưa vào cả thành khay và các điện cực của khay thật (@sec:bnd-relaxation). Theo phép tính đó, điện trường ở mặt trước lon để trần lớn hơn $2E_0$ 3,2 %. Nếu chỉ có hai thành bên, nó sẽ giảm 4,5 %, còn nếu chỉ có hai lá nhôm, nó sẽ tăng 3,6 %, nên hai ảnh hưởng này không cộng lại với nhau. Trong bài thực hành, bạn đo điện trường quanh một lon để trần và một lon quấn băng dính, rồi kiểm tra thừa số 2 (@sec:bnd-can-lab). Chương kết thúc bằng các lỗi hay gặp (@sec:bnd-misconceptions).

E1 đã tìm ra các định luật của trường tĩnh và giải bài toán mặt phẳng dẫn điện bằng một điện tích ảnh. F4 đã cho các phương pháp: tách biến, đa thức Legendre và hàm Bessel, hàm Green và phép lặp trên lưới. Chương này dẫn lại chúng, và dành chỗ cho vai trò của biên. Math 3.0 trình bày lí thuyết hàm điều hoà và phương trình Laplace trong math3:N9, còn các hàm đặc biệt trong math3:N23.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu hai định lí duy nhất của tĩnh điện học và chứng minh chúng từ năng lượng của hiệu hai đáp số;
- dùng tính duy nhất để giải thích vì sao một vật dẫn kín che chắn được phần bên trong nó, và vì sao không trường tĩnh nào giữ được một điện tích ở cân bằng bền;
- tìm trường của các điện tích gần một góc, một quả cầu và một cặp hình trụ bằng phương pháp ảnh điện, và lực mà vật dẫn tác dụng lên điện tích;
- giải phương trình Laplace trong một hộp, quanh một quả cầu và quanh một hình trụ đặt trong điện trường đều, rồi đọc ra điện tích và điện trường ở mặt vật;
- tìm xem trường tắt nhanh thế nào trong một khe, một lỗ hay một ống;
- đo trường quanh một lon để trần và một lon quấn băng dính trong khay nước, rồi so sánh với hình trụ và với phép tính trên lưới cho khay thật.

## Bạn đã sẵn sàng chưa?

Chương này dựa trên E1 và F4. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc lại phần mà câu hỏi chỉ ra.

::: check chk:bnd-ready
1. Viết phương trình Poisson và phương trình Laplace cho thế $V$. Vì sao một thế tuân theo phương trình Laplace không thể có cực đại ở bên trong miền của nó? (E1, @sec:pot-laplace)
2. Điện trường ngay bên ngoài một vật dẫn bằng \qty{300}{V/m}. Mỗi mét vuông mặt vật dẫn mang điện tích bao nhiêu, và điện trường hướng về phía nào? (E1, @sec:gau-conductors)
3. Một điện tích $q$ ở độ cao $h$ phía trên một tấm kim loại rộng nối đất. Ảnh của nó ở đâu, và điện tích bị hút về phía tấm với lực bao nhiêu? (E1, @sec:cap-images)
4. Viết nghiệm tổng quát của phương trình Laplace trong toạ độ cầu cho một thế không phụ thuộc góc phương vị $\phi$. Những số hạng nào được phép ở gần gốc toạ độ, và những số hạng nào ở xa? (F4, @sec:lgd-spheres)
5. Một tấm chữ nhật có một cạnh giữ ở $T_0$ và ba cạnh kia ở không. Mỗi số hạng trong chuỗi cho nhiệt độ của tấm chứa loại hàm nào của $x$ và của $y$? (F4, @sec:sep-plate)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi này về @fig:bnd-predict. Hai lon để trần đứng trong cùng một khay, cách xa nhau, một lon đường kính \qty{73}{mm} và một lon đường kính \qty{10}{mm}. Điện trường ngay trước lon nhỏ lớn hơn điện trường trước lon lớn, nhỏ hơn, hay bằng nhau? @sec:bnd-cylinders trả lời câu hỏi này.

::: figure fig:bnd-predict {fig=e4-01-predict width=0.8}
Khay nhìn từ trên xuống, có hai lá nhôm ở hai đầu, điện trường $E_0$ giữa chúng, và hai lon để trần cách xa nhau: một lon đường kính \qty{73}{mm} và một lon đường kính \qty{10}{mm}. Các điểm ngay trước mỗi lon, ở phía hướng về thế cao hơn, được đánh dấu.
:::
