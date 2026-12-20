---
title: Chúng ta biết luật bình phương nghịch đảo chính xác đến đâu?
source: content/E1-electricity-and-magnetism/01-charge/06-chg-inverse-square.md
source_hash: "901ca04f"
translator: agent
reviewed_by: ""
---

Ba lần đo của Coulomb khớp với $1/r^2$ với sai lệch khoảng mười phần trăm. Giả sử định luật thật là $1/r^{2+\epsilon}$ với một số nhỏ $\epsilon$. $\epsilon$ phải nhỏ đến mức nào? Một chiếc cân xoắn tốt hơn giúp được một chút, nhưng các phép thử tốt nhất dùng một ý tưởng khác, thí nghiệm không, trong đó câu trả lời là "không có gì xảy ra".

## Phép thử của Cavendish

Khoảng năm 1773, [Henry Cavendish]{.idx key="Cavendish, Henry"} giữ cố định một quả cầu kim loại bên trong một quả cầu kim loại rỗng lớn hơn, gồm hai nửa ghép lại, @fig:chg-shell-test. Ông nối hai quả cầu bằng một sợi dây và làm quả cầu ngoài tích điện. Sau đó ông bỏ sợi dây ra, tháo hai nửa quả cầu ngoài đi, và thử quả cầu trong bằng một điện nghiệm [quả cầu bấc]{.idx}. Điện nghiệm không cho thấy điện tích nào.

::: figure fig:chg-shell-test {fig=e1-01-shell-test width=1 alt="Three panels. Panel a: a small metal sphere on an insulating support inside a larger hollow sphere made of two hemispheres; a wire connects them, and the outer sphere carries positive charge on its outer surface. Panel b: the wire is removed. Panel c: the hemispheres are opened and taken away, and an electroscope touched to the inner sphere shows no charge."}
Phép thử không của Cavendish. (a) Nối quả cầu trong với quả cầu ngoài và làm quả cầu ngoài tích điện. (b) Bỏ dây nối. (c) Mở quả cầu ngoài: quả cầu trong không có điện tích. Với định luật tỉ lệ nghịch với bình phương khoảng cách, nó phải không có điện tích. Với $1/r^{2+\epsilon}$, nó sẽ có một điện tích tăng theo $\epsilon$.
:::

Vì sao phép thử này kiểm tra được số mũ? Ở Chương 3, bạn chứng minh rằng với một định luật tỉ lệ nghịch đúng với bình phương khoảng cách, các điện tích trên một vỏ dẫn điện kín hoàn toàn không tác dụng lực lên một điện tích bên trong nó. Lực đẩy của phần vỏ ở gần và của phần vỏ ở xa triệt tiêu nhau đúng hoàn toàn. Nhìn từ bên trong, mảnh vỏ mà một hình nón hẹp cắt ra ở phía xa có diện tích tăng theo $r^2$, còn lực của nó giảm theo $1/r^2$. Với bất kì số mũ nào khác, chúng không triệt tiêu nhau. Khi đó điện tích trên quả cầu ngoài sẽ đẩy hoặc hút điện tích theo sợi dây sang quả cầu trong, và quả cầu trong sẽ giữ lại một ít điện tích khi dây bị cắt. Cavendish không thấy điện tích nào, và từ độ nhạy của điện nghiệm, ông kết luận rằng $|\epsilon| < 1/50$ [@cavendish1879].

Cavendish không bao giờ công bố công trình này. Một thế kỉ sau, James Clerk Maxwell tìm thấy nó trong giấy tờ của ông, công bố nó năm 1879, và lặp lại phép thử với dụng cụ tốt hơn: Maxwell tìm được $|\epsilon| < 1/21600$ [@cavendish1879].

## Ngày càng chính xác hơn

Các nhà thực nghiệm sau này thay quả cầu bấc bằng các bộ khuếch đại nhạy, và thay điện tích không đổi bằng một hiệu điện thế xoay chiều, để một hiệu ứng nhỏ xíu lặp lại nhiều lần trong một giây. Năm 1936, [Plimpton]{.idx key="Plimpton, S. J."} và [Lawton]{.idx key="Lawton, W. E."} tìm được $|\epsilon| < 2 \times 10^{-9}$ [@plimpton1936]. Bartlett, Goldhagen và Phillips dùng năm quả cầu lồng nhau và tìm được $|\epsilon| < 1{,}3 \times 10^{-13}$ [@bartlett1970]. Năm 1971, [Williams]{.idx key="Williams, E. R."}, [Faller]{.idx key="Faller, J. E."} và [Hill]{.idx key="Hill, H. A."} đo được $\epsilon = (2{,}7 \pm 3{,}1) \times 10^{-16}$, tức là bằng không trong phạm vi độ bất định [@williams1971]. @fig:chg-exponent-bounds cho thấy sự tiến bộ đó.

::: figure fig:chg-exponent-bounds {fig=e1-01-exponent-bounds width=1 alt="A plot of the upper bound on the absolute value of epsilon, on a log scale from 1 down to 10 to the minus 17, against the year from 1760 to 1980. Points: Cavendish 1773 at 0.02, Maxwell 1879 at 4.6 times 10 to the minus 5, Plimpton and Lawton 1936 at 2 times 10 to the minus 9, Bartlett and others 1970 at 1.3 times 10 to the minus 13, and Williams and others 1971 at 6 times 10 to the minus 16. The bounds fall by fourteen powers of ten in two hundred years."}
Cận trên của $|\epsilon|$ trong $1/r^{2+\epsilon}$ từ các phép thử không, theo năm thực hiện phép thử [@tu2005]. Với Williams, Faller và Hill, điểm trên hình là kết quả của họ cộng với độ bất định.
:::

Vậy số mũ trong định luật Coulomb khác 2 không quá $10^{-15}$, ở thang phòng thí nghiệm. [Định luật tỉ lệ nghịch với bình phương khoảng cách]{.idx key="định luật nghịch đảo bình phương"} là một trong những định luật được kiểm chứng tốt nhất của vật lí.

::: remark rem:chg-photon-mass (Nơi định luật có thể sai)
Một số mũ đúng bằng 2 gắn với một sự thật về ánh sáng. Nếu photon có một khối lượng nhỏ, lực điện sẽ giảm nhanh hơn $1/r^2$ ở khoảng cách lớn. Vì vậy, các phép thử của mục này cũng cho các cận trên của [khối lượng photon]{.idx key="photon!khối lượng của"} [@tu2005]. Ở khoảng cách rất ngắn, nhỏ hơn nhiều so với nguyên tử, vật lí lượng tử làm thay đổi định luật, và các cuốn sách về vật lí lượng tử và vật lí hạt sẽ trình bày điều đó. Với mọi khoảng cách trong cuốn sách này, từ nguyên tử đến đường dây tải điện, định luật Coulomb nghiệm đúng.
:::

::: check chk:chg-inverse-square
1. Trong phép thử của Cavendish, kết quả nào sẽ cho thấy định luật lực không tỉ lệ nghịch với bình phương khoảng cách?
2. Vì sao một [thí nghiệm không]{.idx} lại nhạy hơn một phép đo trực tiếp lực ở hai khoảng cách?
:::
