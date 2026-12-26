---
title: Ghi chú
source: content/M3-analytical-mechanics/02-the-lagrangian/notes.md
source_hash: "91e020bf"
translator: agent:m1ch12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Lagrange công bố các phương trình của chương này trong cuốn *Méchanique analitique* năm 1788 [@lagrange1788]. Ông xuất phát từ nguyên lí vận tốc ảo và nguyên lí d'Alembert, như Chương 1 đã làm, và viết các vị trí theo những tọa độ bất kì phù hợp với liên kết. Bước chuyển từ gia tốc sang động năng là của ông, và việc dùng một hàm duy nhất của các vị trí, mà đạo hàm của nó cho mọi lực hoạt động, cũng vậy. Cái tên "hàm Lagrange" cho $K - U$ ra đời muộn hơn nhiều. Lagrange đã dùng phương pháp này từ bài luận đoạt giải năm 1764 về bình động của Mặt Trăng. Bình động là sự lắc chậm cho phép ta thấy hơn một nửa bề mặt của nó một chút. Bộ điều tốc li tâm của @sec:lag-turning-hoop cũng lâu đời như cuốn sách. James Watt lắp nó vào máy hơi nước của ông năm 1788, và bài báo năm 1868 của Maxwell về bộ điều tốc đã mở đầu lí thuyết điều khiển.
:::

::: note {for=history}
Chính Lagrange đã dùng nhân tử cho các lực liên kết, trong cùng cuốn sách năm 1788. Rayleigh đưa ra hàm tiêu tán trong một bài báo năm 1873 về các định lí tổng quát của dao động [@rayleigh1873]. Ông trình bày nó đầy đủ trong cuốn *Theory of Sound* năm 1877 [@rayleigh1877, Mục 81]. Ông muốn nghiên cứu dao động nhỏ của dây đàn, chuông và ống đàn organ mất năng lượng chậm. Một hàm duy nhất của các tốc độ làm cho các số hạng lực cản dễ xử lí như động năng và thế năng. Ma sát ở chốt của @ex:lag-bolt-friction là loại bài toán của ông: lực cản yếu trải trên các mode, mỗi mode mất phần riêng của mình.
:::

## Đi tiếp về đâu

Chương này đã đưa ra phương trình Lagrange cho các hệ holonom có lực sinh ra từ một thế năng, và áp dụng chúng cho thước, hạt cườm và vòng quay. Sau đó chương đã lấy lại phản lực liên kết bằng nhân tử Lagrange, và thêm ma sát cùng lực cản bằng hàm tiêu tán Rayleigh. Chương 3 tìm lại chính các phương trình này từ một ý khác: chuyển động làm cho tích phân của $\mathcal{L}$ theo thời gian dừng, và điều đó giải thích dấu trừ trong $K - U$. Chương 4 biến các đại lượng bảo toàn của @sec:lag-worked-systems và @sec:lag-turning-hoop thành một quy tắc gắn mỗi đại lượng với một đối xứng của $\mathcal{L}$. Chương 6 xét dao động nhỏ của mọi hệ gần một cực tiểu của $U$, như @sec:lag-worked-systems đã làm với hai thước. Sự tách xa của hai lần chạy con lắc kép là chủ đề của hỗn loạn, mà một tập sau sẽ bàn đến.

## Các sách khác

Taylor [@taylor2005, Chương 7] rút ra phương trình Lagrange từ nguyên lí Hamilton, không phải từ nguyên lí d'Alembert, và giải nhiều hệ, trong đó có hạt cườm trên vòng quay. Goldstein, Poole và Safko [@goldstein2002classical, Chương 1] đi theo con đường của chương này, từ nguyên lí d'Alembert, trong vài trang. Landau và Lifshitz [@landau1976, Mục 2 đến 5] xuất phát từ tác dụng và viết hàm Lagrange của nhiều hệ một cách rất gọn. José và Saletan [@jose1998, Chương 2] trình bày hình học đằng sau các phương trình.
