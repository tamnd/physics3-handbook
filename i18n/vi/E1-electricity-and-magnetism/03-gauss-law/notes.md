---
title: Ghi chú
source: content/E1-electricity-and-magnetism/03-gauss-law/notes.md
source_hash: "91609c8d"
translator: agent:e1ch03
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Định luật mang tên Carl Friedrich Gauss, người đã chứng minh định lí về thông lượng của một lực tỉ lệ nghịch với bình phương khoảng cách. Ông làm điều này trong các công trình về lực hút giữa các vật và về từ học, vào nửa đầu thế kỉ mười chín. Faraday tìm ra cùng nội dung vật lí đó bằng thí nghiệm: trong thí nghiệm thùng đá năm 1843 của ông, điện tích mà một bình kim loại kín cho thấy không phụ thuộc vào chỗ quả cầu tích điện được treo bên trong nó. Maxwell đưa định luật thành một trong các phương trình trường của ông. Feynman, Leighton và Sands trình bày nội dung vật lí của định luật trong Chương 4 của họ [@feynman1964].
:::

Faraday dựng khối lập phương lớn của ông năm 1836. Nó có cạnh 12 foot, một khung gỗ phủ dây đồng, giấy và các dải lá thiếc, và đặt trên các vật cách điện. Ông đi vào trong nó với các điện nghiệm và nến, trong khi một máy tích điện cho nó đến khi tia lửa bắn ra từ mặt ngoài. Ở bên trong, ông không thấy tác dụng nào của điện tích. Năm 1843 ông mô tả thùng đá trong một lá thư ngắn [@faraday1843].

Nhiều người cùng có công với định lí divergence. Lagrange và Gauss dùng các trường hợp riêng của nó cho lực hút giữa các vật, và Ostrogradsky trình bày một chứng minh tổng quát trước Viện Hàn lâm Khoa học ở Paris năm 1826. Green dùng nó năm 1828 trong tiểu luận của ông về điện và từ. Maxwell dùng từ "convergence" cho divergence mang dấu trừ. Clifford đặt tên cho divergence năm 1878, và kí hiệu $\nabla\cdot$ đến cùng với cách viết vectơ của Gibbs và Heaviside vào cuối thế kỉ mười chín.

Số liệu Carnegie được đo trong chuyến đi biển cuối cùng của tàu Carnegie, từ 1928 đến 1929. Chuyến đi này đo điện trường trên các đại dương, xa bụi và khói của đất liền. Chuyến đi kết thúc khi con tàu bốc cháy ở cảng Apia, Samoa, vào tháng Mười Một năm 1929. Harrison [@harrison2013] đã tìm lại các bảng số liệu theo giờ gốc, kiểm tra chúng và khớp lại chúng; các tệp trong `data/E1/carnegie-curve/` cho nguồn và các phép kiểm tra của những giá trị trong @fig:gau-carnegie. Feynman, Leighton và Sands trình bày rõ ràng về điện của khí quyển trong Chương 9 của họ [@feynman1964].

## Đi tiếp về đâu

Chương 4 giới thiệu điện thế. Nó dùng điện trường của mặt cầu và mặt phẳng từ chương này. Nó cũng cho thấy điện thế giảm dọc theo một đường sức. @sec:gau-conductors dùng điều này để chứng tỏ rằng trong một lỗ rỗng của một vật dẫn không có điện trường. Với điện thế, $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ trở thành phương trình Poisson. Chương 5 dùng $E = \sigma/\varepsilon_0$ ở mặt một vật dẫn để giải thích cột thu lôi và để tìm điện trường giữa hai bản của một tụ điện. Chương 8 phát biểu cùng định luật cho từ trường, trong đó thông lượng qua mọi mặt kín bằng không, và Chương 12 đưa định luật Gauss, ở dạng vi phân, thành phương trình đầu tiên trong các phương trình Maxwell. Chương 13 dùng lại một lưới dây kim loại, làm kính phân cực cho sóng. Với lực hấp dẫn, cùng định luật đó cho trường bên trong Trái Đất mà địa chấn học đo được [@dziewonski1981].

## Các sách khác

Purcell và Morin [@purcell2013] suy ra định luật Gauss trong Chương 1 của họ và dạng vi phân trong Chương 2, với nhiều ví dụ ở mức của cuốn sách này. Griffiths [@griffiths2017] trình bày định luật và cách dùng nó với tính đối xứng trong Chương 2 của ông, ở mức cao hơn cuốn sách này một chút. Feynman, Leighton và Sands [@feynman1964] giải thích thông lượng bằng dòng chảy của một chất lưu, như @sec:gau-flux làm.

Chapman, Hewett và Trefethen [@chapman2015] tính sự che chắn của một lồng bằng dây trong hai chiều, như @fig:gau-faraday-cage làm, và so sánh nó với các khẳng định của sách giáo khoa. Họ thấy rằng điện trường lọt vào trong chỉ giảm tỉ lệ với khoảng cách giữa các dây, chứ không giảm theo hàm mũ như một số sách giáo khoa viết.
