---
title: Ghi chú
source: content/Q3-advanced-quantum-mechanics/01-symmetry/notes.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Khi Eugene Wigner bắt đầu dùng lí thuyết nhóm cho nguyên tử, nhiều nhà vật lí không thích điều đó. Họ vừa mới học ma trận xong, thế mà giờ lại bị bảo phải học cả nhóm. Có người gọi đó là "bệnh dịch nhóm". Cuốn sách của Wigner ra đời bằng tiếng Đức năm 1931 [@wigner1931]. Từ đó đến nay, giáo trình nào cũng có các kết quả của ông, còn hai chữ bệnh dịch thì đã bị quên.
:::

Cơ học cổ điển đi trước. Năm 1918, Emmy Noether tìm ra đối xứng và đại lượng bảo toàn gắn với nhau thế nào [@noether1918]. Người ta nhờ bà giúp vì trong lí thuyết hấp dẫn mới của Einstein, năng lượng cư xử rất lạ. Câu trả lời của bà đúng cho mọi lí thuyết viết được bằng một tác dụng. Chương 5 cho thấy tác dụng có liên quan gì với cơ học lượng tử.

Định lí Wigner nằm trong một đoạn ngắn của cuốn sách. Chứng minh của ông để lại vài bước cho người đọc, và về sau có những người khác lấp các chỗ trống ấy. Năm 1964, Valentine Bargmann đưa ra một chứng minh không cần cơ sở đặc biệt nào, cũng không phải xét một danh sách dài các trường hợp [@bargmann1964]. Chứng minh trên quả cầu các hướng ở @sec:sym-wigner chỉ là trường hợp hai trạng thái.

Việc cái gương có thể hỏng là một cú sốc. Mùa hè năm 1956, hai cách phân rã của cái có vẻ là cùng một hạt cho những trạng thái cuối có tính chẵn lẻ trái ngược nhau. Lee và Yang hỏi xem điều gì đã được biết chắc. Họ tìm thấy nhiều bằng chứng cho cái gương ở nguyên tử và hạt nhân, còn ở các phân rã yếu thì chẳng có bằng chứng nào [@lee1956]. Họ đề nghị vài phép thử. Chưa đầy nửa năm sau, phép thử đầu tiên đã được làm [@wu1957].

## Ứng dụng ngày nay

Trước khi tính bất cứ điều gì, các nhà hoá học sắp xếp những dao động và orbital của một phân tử theo các đối xứng của nó. Các bảng dùng cho việc này có trong mọi giáo trình quang phổ. Hãy lấy một phân tử mà phép nghịch đảo để yên. Một dao động chẵn trong phép nghịch đảo thì không hấp thụ ánh sáng hồng ngoại. Một dao động lẻ thì không tán xạ ánh sáng kèm theo đổi màu. Vậy hai loại quang phổ không có vạch nào chung.

Các khối trong @fig:sym-blocks là việc hằng ngày trên những máy tính lớn. Bảng số của một chuỗi spin có thể có hàng tỉ hàng. Khi được sắp xếp theo các phép dời, phép quay và gương, nó tách thành những khối vừa với bộ nhớ.

Bước không bao giờ làm thay đổi độ dài, trong @exr:sym-step-count, là trái tim của nhiều chương trình theo dõi một hàm sóng theo thời gian.

Ba nguyên tử hiđrô xếp thành vòng không chỉ là một trò chơi. Ion của @fig:sym-ring khởi đầu phần lớn hoá học trong các đám mây giữa những vì sao [@geballe1996]. Nó dễ dàng cho đi proton thừa của mình, và chất nào nhận proton ấy thì có thể phản ứng tiếp.

## Sách khác

Sakurai và Napolitano dành riêng một chương cho đối xứng, có cả tính chẵn lẻ và phép đảo ngược chuyển động [@sakurai2020]. Weinberg dành cho các đối xứng một chỗ lớn giữa những nguyên lí chung trong Chương 3 của ông. Ông tìm ra động lượng và năng lượng từ các phép dời trong không gian và trong thời gian [@weinberg2015]. Shankar có một chương rõ ràng về các đối xứng và hệ quả của chúng, trong đó phép dời được dựng từ những bước nhỏ [@shankar1994]. Bài giảng của Feynman về đối xứng và các định luật bảo toàn rất hợp để đọc cạnh @sec:sym-steps [@feynman1965].

## Thảo luận

- Qua vô tuyến, bạn nói với một người lạ ở rất xa: "Tim nằm ở bên trái." Nếu người ấy không nhìn thấy bất cứ thứ gì bạn nhìn thấy, bạn sẽ giải thích "trái" nghĩa là gì bằng cách nào?
- Một khuôn mặt trong gương gần như không đổi. Đó là đối xứng của các định luật hay của khuôn mặt?
- "Không có gì khác" và "không ai nhận ra được" có phải là một không?
- Định luật của vòng nguyên tử có đối xứng, còn electron ở nguyên tử 1 thì không. Bạn có tìm được trường hợp tương tự trong một trò chơi hay trong một thành phố không?
- Vì sao ta dễ chấp nhận phép quay một góc bất kì là đối xứng hơn là chấp nhận một cái gương?
- Hình in trên quả bóng đá phá vỡ đối xứng nào của nó? Điều đó có quan trọng với đường bay không?
- Một người bạn nói: "Dấu sao chỉ đổi dấu của $i$, mà chẳng ai đo được $i$." Trong câu này có gì đúng, và có gì sai?
- Nếu bạn thấy hai mức có chung năng lượng, bạn làm thế nào để biết đó có phải là ngẫu nhiên không?
- Một bảng đã sắp xếp dễ giải hơn một bảng chưa sắp xếp. Ở đâu nữa, sắp xếp giúp ta đỡ việc?
- Trước năm 1956, cái gương chưa bao giờ hỏng, nên ai cũng tin nó. Bạn tin quy tắc nào khác vì cùng lí do đó?
