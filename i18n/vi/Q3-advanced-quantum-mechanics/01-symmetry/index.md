---
title: Tính đối xứng trong cơ học lượng tử
source: content/Q3-advanced-quantum-mechanics/01-symmetry/index.md
source_hash: "33668c96"
translator: agent
reviewed_by: ""
---

::: figure fig:sym-opening {fig=q3-01-opening width=1}
Một phân rã và ảnh gương của nó. (a) Những hạt nhân coban quay theo cùng một chiều, vẽ gộp thành một quả cầu nhìn từ bên cạnh. Độ dài của mỗi mũi tên mảnh cho biết có bao nhiêu electron bay ra theo hướng ấy. Phần lớn bay ra ngược chiều spin $\mathbf{I}$. (b) Ảnh trong gương (đường kép) quay theo chiều kia, nên spin của nó chỉ về phía ngược lại. Trong ảnh, phần lớn electron bay ra theo chiều spin. Chưa ai từng thấy coban phân rã như (b). Các độ dài được tính cho electron có tốc độ bằng 0,6 lần tốc độ ánh sáng.
:::

Một người bạn cho bạn xem một đoạn phim ngắn quay một con lắc nặng. Nó chỉ đung đưa vài lần. "Có thể mình đã giở trò," bạn ấy nói. "Biết đâu mình quay nó trong gương, hoặc biết đâu phim đang chạy ngược. Cậu có nhận ra không?" Bạn xem kĩ từng chi tiết mà vẫn không nói được. Con lắc trong gương chuyển động như một con lắc thật có thể chuyển động, và con lắc trong đoạn phim chạy ngược cũng thế.

Cho đến năm 1956, hầu như nhà vật lí nào cũng tin rằng điều này đúng với cả tự nhiên. Bất cứ cảnh gì bạn thấy trong gương cũng có thể xảy ra ở ngoài gương. Rồi Tsung-Dao Lee và Chen-Ning Yang đi tìm bằng chứng. Họ thấy rằng chưa ai từng kiểm tra điều đó với lực làm các hạt nhân phân rã [@lee1956]. Chien-Shiung Wu và các cộng sự làm phép thử với coban, được làm lạnh đến một phần trăm độ trên độ không tuyệt đối [@wu1957]. Đoạn phim của phân rã này nhìn trong gương thì sai, @fig:sym-opening.

Vậy tính đối xứng không phải là chuyện sở thích, và nó cũng không tự nhiên mà đúng. Nó là một khẳng định về một định luật của tự nhiên, và thí nghiệm có thể bác bỏ nó. Nhưng ở đâu có đối xứng, ở đó bạn có công cụ mạnh nhất. Nó cho bạn biết đại lượng nào không đổi, mức nào có chung năng lượng, và tích phân nào bằng không. Muốn biết tất cả những điều ấy, bạn không phải giải một phương trình nào.

Ở Q2, bạn đã dùng công cụ này nhiều lần, hết trường hợp này đến trường hợp khác. Một cái gương cho bạn các trạng thái chẵn và lẻ, một phép dời cho bạn động lượng, một phép quay cho bạn mômen động lượng. Chương này hỏi các trường hợp ấy có gì chung. Mục 1 nói đối xứng là gì, với hai phép thử mà một phép biến đổi trạng thái phải vượt qua (@sec:sym-what). Mục 2 tìm những toán tử vượt qua phép thử thứ nhất. Có hai loại, và loại thứ hai đặt dấu sao vào mọi con số (@sec:sym-operators). Mục 3 chứng tỏ rằng không có loại thứ ba (@sec:sym-wigner). Ở Mục 4, bạn ghép một phép biến đổi lớn từ rất nhiều phép nhỏ. Đằng sau mỗi họ biến đổi, bạn tìm thấy một đại lượng đo được (@sec:sym-steps). Mục 5 nói về cái gương. Chỉ nhìn qua, bạn đã biết những tích phân nào bằng không, và những mũi tên nào không quay ngược lại khi cả không gian bị lộn ngược (@sec:sym-parity).

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được thế nào là một đối xứng của một hệ, và kiểm tra xem một phép biến đổi có phải là đối xứng không;
- nhìn vào một bảng số mà biết toán tử có unita hay không;
- tính toán với một toán tử đặt dấu sao vào mọi con số;
- phát biểu định lí Wigner, và chứng minh nó cho một hệ có hai trạng thái;
- dựng một phép dời, một phép quay và một bước thời gian từ nhiều bước nhỏ;
- tìm đại lượng bảo toàn ứng với một đối xứng;
- tìm các mức có chung năng lượng mà không giải phương trình;
- nói được đại lượng nào đổi dấu khi cả không gian bị lộn ngược, và đại lượng nào không;
- dùng tính chẵn lẻ để tìm những tích phân bằng không, và để tách một bảng lớn thành hai bảng nhỏ.

## Kiến thức cần có

Bạn cần các quy tắc của cơ học lượng tử ở Q2: trạng thái, tích trong và xác suất (@law:brk-rules), và ma trận với các giá trị riêng (@sec:brk-observables). Bạn nên biết ma trận unita là gì (@eq:brk-unitary), và một giao hoán tử cho ra đại lượng bảo toàn như thế nào (@sec:cmt-conserved). Các ví dụ dùng quả cầu các hướng của spin (@fig:spn-ball) và phép quay của spin (@eq:spn-turn). Chúng cũng dùng tính chẵn lẻ của các trạng thái nguyên tử (@eq:agm-parity). Các trục trong gương và giả vectơ có ở F4 (@sec:tns-invariants).

## Dự đoán

Trước khi đọc tiếp, hãy ghi lại các câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương này.

1. Bạn ngồi trong một phòng thí nghiệm không có cửa sổ. Ban đêm, ai đó đã xoay cả toà nhà đi $30°$. Bạn có phát hiện được bằng một con lắc không? Bằng một la bàn thì sao?
2. Ba nguyên tử giống nhau nằm ở các đỉnh của một tam giác đều. Có bao nhiêu cách đặt tam giác ấy trùng lên chính nó?
3. Bạn lấy một hàm sóng và đặt dấu sao vào mọi con số. Electron đang chạy sang phải. Sau phép biến đổi này, nó làm gì?
4. Bạn muốn có một dụng cụ lật mọi spin thành spin ngược lại, dù nó đang chỉ theo hướng nào. Có chế tạo được không?
5. Bạn biết một toán tử làm gì trong một bước rất nhỏ. Bạn có biết luôn nó làm gì trong một bước lớn không?
6. Một electron chạy quanh một vòng gồm ba nguyên tử giống nhau. Nó có ba mức. Bạn chờ đợi bao nhiêu năng lượng khác nhau?
7. Cả không gian bị lộn ngược, sao cho mỗi điểm $\mathbf{r}$ đi đến $-\mathbf{r}$. Một bánh xe đang quay sang trái. Sau đó nó quay theo chiều nào?
8. Một bảng có 8 hàng và 8 cột thuộc về một hệ có gương. Trước khi bắt tay vào tính, bạn thu nhỏ được bài toán đến mức nào?
