---
title: Vì sao phải đo
source: content/F2-measurement-and-uncertainty/01-why-measure/index.md
source_hash: "49fc0a0f"
translator: agent
reviewed_by: ""
---

::: figure fig:msr-three-scales {fig=f2-01-opening width=1}
(a) Một túi bột trên ba chiếc cân nhà bếp, các cân chỉ 497 g, 500 g và 503 g. (b) Ba số đọc là ba điểm trên một trục khối lượng, mỗi điểm có một vạch dài một độ bất định chuẩn, 3 g, về mỗi phía. Các vạch của ba số đọc chồng lên nhau.
:::

Hãy đặt một túi bột lần lượt lên ba chiếc cân nhà bếp. Cân thứ nhất chỉ 497 g, cân thứ hai 500 g và cân thứ ba 503 g (@fig:msr-three-scales a). Trên túi ghi 500 g. Cân nào đúng? Cân thứ nhất có hỏng không? Bạn có nên trả cân thứ ba lại cửa hàng không? Chưa câu hỏi nào trong số này có câu trả lời, vì ba con số đó chưa phải là các kết quả. Một số đọc 497 g cho biết màn hình đã hiện gì. Nó không cho biết khối lượng của túi có thể cách 497 g bao xa.

Giả sử bạn biết nhiều hơn. Giả sử mỗi cân đã được kiểm tra với các khối lượng đã biết, và mỗi lần kiểm tra cho thấy một số đọc có thể lệch khoảng 3 g về một trong hai phía. Khi đó ba số đọc trở thành ba phát biểu có cùng một dạng. Khối lượng ở gần 497 g, xê dịch 3 g; gần 500 g, xê dịch 3 g; gần 503 g, xê dịch 3 g. Vẽ trên một trục, với một vạch 3 g về mỗi phía của mỗi điểm, ba phát biểu chồng lên nhau (@fig:msr-three-scales b). Các cân không mâu thuẫn với nhau. Chúng phù hợp với nhau đến mức mà các cân có chất lượng như thế có thể phù hợp, và túi bột rất có thể nặng 500 g.

Cái "xê dịch 3 g" ấy là chủ đề của cuốn sách này. Nó có tên là độ bất định, và có một phương pháp chỉ cho bạn cách tìm nó, cách mang nó qua một phép tính và cách báo cáo nó. Các viện đo lường quốc gia, các phòng thí nghiệm hiệu chuẩn và các bài báo công bố hằng số của tự nhiên đều dùng phương pháp này. Nó được trình bày trong hai tài liệu, Hướng dẫn biểu thị độ bất định của phép đo (GUM) [@jcgm2008gum] và Từ vựng quốc tế về đo lường học (VIM) [@jcgm2012vim]. Cuốn sách này dùng đúng các từ ngữ của hai tài liệu ấy.

Ta bắt đầu với các từ ngữ và khung chung: phép đo là gì, và điều gì làm cho một kết quả trở nên đầy đủ. Một kết quả đầy đủ có ba phần: một giá trị, một độ bất định và một đơn vị. Sai số của một phép đo thì không bao giờ biết được, còn độ bất định của nó thì nêu ra được, và sự khác biệt ấy đi suốt cuốn sách. Sau đó ta hỏi các đơn vị từ đâu mà có. Từ năm 2019, SI cố định giá trị của bảy hằng số của tự nhiên, và kilôgam được suy ra từ hằng số Planck. Một chuỗi các phép hiệu chuẩn dẫn từ các hằng số ấy tới chiếc cân trong bếp nhà bạn, và ta lần theo từng mắt xích của nó. Trên đường đi, ta gặp câu hỏi mà cả cuốn sách sẽ trả lời từng bước: một chiếc điện thoại đo được gia tốc rơi tự do $g$ tốt đến đâu? Trong bài thực hành, bạn kiểm tra một cân nhà bếp bằng các đồng xu có khối lượng đã biết, và viết kết quả đầu tiên của cuốn sách bằng lời.

## Mục tiêu

Sau chương này bạn có thể:

- gọi tên đại lượng đo của một phép đo, và viết một kết quả đầy đủ: một giá trị, một độ bất định và một đơn vị;
- quyết định hai kết quả của cùng một đại lượng có tương thích hay không, từ hiệu các giá trị của chúng và độ bất định chuẩn của hiệu đó;
- phân biệt sai số đo với độ bất định, và nói vì sao cái thứ nhất không bao giờ biết được còn cái thứ hai có thể nêu ra;
- dùng các từ độ chính xác và độ chụm như VIM định nghĩa;
- mô tả SI năm 2019, trong đó bảy hằng số có giá trị chính xác, và nói giây, mét và kilôgam đến từ chúng như thế nào;
- mô tả cân Kibble và quả cầu silicon, và đọc các giá trị đo được của hằng số Planck đã cố định giá trị của nó;
- đi theo một chuỗi các phép hiệu chuẩn từ SI đến cân nhà bếp của bạn, và nói liên kết chuẩn đo lường nghĩa là gì;
- kiểm tra một cân nhà bếp với các đồng xu có khối lượng đã biết, và nêu cân đọc tốt đến đâu.

## Bạn đã sẵn sàng chưa?

Chương này dùng kiến thức đo lường và đại số ở trường phổ thông: các đơn vị và tiền tố của chúng, lũy thừa của mười, giá trị trung bình của vài con số và phần trăm (S23). Hãy thử làm các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần của S23 mà câu hỏi ghi tên.

::: check chk:msr-why-ready
1. Viết 0,000 035 kg theo gam và theo miligam, và 2,5 μg theo kilôgam. (S23, đơn vị và tiền tố)
2. Viết $6{,}626 \times 10^{-34}$ chia cho $6{,}022 \times 10^{23}$ dưới dạng lũy thừa của mười, với ba chữ số. (S23, lũy thừa của mười)
3. Bốn học sinh đo thời gian một dao động của một con lắc và được 1,81 s, 1,78 s, 1,84 s và 1,79 s. Tìm giá trị trung bình và độ trải từ số nhỏ nhất đến số lớn nhất. (S23, các số đọc lặp lại)
4. Một cân chỉ 503 g cho một túi 500 g. Cân chỉ cao hơn bao nhiêu phần trăm? (S23, phần trăm)
5. Một cái thước có vạch chia mỗi milimét. Đầu một cây bút chì nằm giữa các vạch 143 mm và 144 mm, gần vạch 144 hơn. Bạn ghi độ dài là bao nhiêu, và vì sao? (S23, đọc một thang đo)
:::

## Dự đoán

::: figure fig:msr-predict {fig=f2-01-predict width=1}
Hai cặp kết quả, mỗi kết quả vẽ thành một điểm có một vạch dài một độ bất định chuẩn về mỗi phía. (a) Khối lượng của một túi: 497 g và 503 g, mỗi giá trị có độ bất định chuẩn 3 g. (b) Chiều dài của một cái bàn: 1502,0 mm và 1504,0 mm, mỗi giá trị có độ bất định chuẩn 0,5 mm.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho các câu hỏi sau về @fig:msr-predict. Trong cặp (a) hai giá trị khác nhau 6 g, và trong cặp (b) khác nhau 2,0 mm. Cặp nào bất đồng nhiều hơn? So sánh một hiệu tính bằng gam với một hiệu tính bằng milimét có công bằng không, và nếu không thì nên so sánh nó với cái gì? Có cặp nào cho thấy một trong hai phép đo đã sai không? @sec:msr-measurement cho một quy tắc để trả lời, và @exr:msr-predict-check yêu cầu bạn áp dụng nó.
