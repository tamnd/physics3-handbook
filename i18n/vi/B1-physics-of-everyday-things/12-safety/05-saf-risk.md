---
title: Tốc độ và nguy cơ
source: content/B1-physics-of-everyday-things/12-safety/05-saf-risk.md
source_hash: "3a5eaefc"
translator: agent
reviewed_by: ""
---

Các mục trước theo dõi các lực trong một vụ va chạm. Mục này nhìn vào nhiều vụ va chạm cùng lúc, để xem tốc độ làm thay đổi mức thương vong ra sao. Có hai loại bằng chứng. Loại thứ nhất đến từ những vụ va chạm được chuyên gia khảo sát ngay tại hiện trường, nơi biết được tốc độ của từng cú va. Loại thứ hai đến từ những con đường mà tốc độ trung bình của dòng xe đã tăng lên hay giảm xuống. Ở đó người ta đếm số người chết trước và sau thay đổi.

## Năng lượng tăng theo bình phương

Một chiếc ô tô đâm vào người hay vào tường mang theo động năng $\tfrac12 m v^2$ của nó vào vụ va chạm. Năng lượng tăng theo bình phương của tốc độ. Một chiếc xe chạy $\qty{50}{km/h}$ có năng lượng gấp $(50/30)^2 = 2{,}8$ lần chính chiếc xe ấy khi chạy $\qty{30}{km/h}$. Người đi bộ không có vùng biến dạng, cũng không có dây an toàn. Khi đầu xe va vào một người, nó đẩy cơ thể lên tới tốc độ của chính nó. Sau đó cơ thể đập vào nắp capô, kính chắn gió hoặc mặt đường. Vì vậy tốc độ va chạm quyết định độ mạnh của mọi cú đập về sau.

## Đường cong nguy cơ của người đi bộ

Richards tập hợp những người đi bộ bị đầu ô tô đâm ở Anh từ năm 2000 tới 2009, từ hai nguồn [@richards2010]. Các nhóm của nghiên cứu On the Spot tới hiện trường chỉ vài phút sau vụ va chạm. Họ ước tính tốc độ va chạm từ các vết trên mặt đường và trên xe. Hồ sơ của cảnh sát về các vụ tai nạn chết người cho phần còn lại. Mẫu gồm 197 người đi bộ ở mọi lứa tuổi, trong đó 66 người đã chết. Richards khớp một đường cong logistic cho nguy cơ tử vong $P$ theo tốc độ va chạm $v$:
$$ P = \frac{1}{1 + e^{-z}} , \qquad z = -7.850 + 0.1095\, \frac{v}{\qty{1}{km/h}} . $$ {#eq:saf-risk}
Đường cong logistic đi lên từ 0 tới 1 theo hình chữ S (math3:P2). Ở $\qty{30}{km/h}$ đường khớp cho nguy cơ $1{,}0\,\%$. Ở $\qty{50}{km/h}$ nó cho $8{,}5\,\%$, còn ở $\qty{80}{km/h}$ là $71\,\%$. Một nửa số người đi bộ chết ở $7{,}850/0{,}1095 = \qty{72}{km/h}$. Cứ thêm $\qty{10}{km/h}$ thì tỉ số giữa chết và sống, $P/(1 - P)$, lại nhân lên $e^{1{,}095} = 3{,}0$ lần.

Đường cong này không chính xác tuyệt đối. Mẫu chỉ có 66 ca tử vong, nên sai số của đường khớp khá rộng. Ở $\qty{48}{km/h}$ (30 dặm một giờ), giá trị tốt nhất là $7{,}1\,\%$, nhưng khoảng tin cậy $95\,\%$ trải từ 2,5 tới $19\,\%$. Ở $\qty{64}{km/h}$, giá trị tốt nhất là $31\,\%$, và khoảng tin cậy trải từ 7,8 tới $70\,\%$. @fig:saf-risk vẽ đường cong cùng các khoảng ấy. Hình còn vẽ nguy cơ ở 30 và 40 dặm một giờ theo hai nghiên cứu khác, được Richards khớp theo cùng một cách. Nghiên cứu của Ashton và Mackay ở Anh vào thập niên 1970 cho nguy cơ cao hơn. Nghiên cứu GIDAS của Đức, với 490 người đi bộ từ 15 tuổi trở lên bị đâm từ năm 1999 tới 2007, cho nguy cơ thấp hơn [@rosen2009]. Khoảng tin cậy của mỗi đường cong đều chứa các đường cong kia.

::: figure fig:saf-risk {fig=b1-12-risk width=0.9 interactive=saf-risk}
Nguy cơ tử vong của người đi bộ bị đầu ô tô đâm, theo tốc độ va chạm. Đường cong là đường khớp logistic của @eq:saf-risk cho 197 người đi bộ ở mọi lứa tuổi ở Anh, từ năm 2000 tới 2009, có trọng số theo số liệu toàn quốc. Các vạch là khoảng tin cậy $95\,\%$ của nó [@richards2010]. Các vòng tròn rỗng là nghiên cứu của Ashton và Mackay (Anh, thập niên 1970, mọi lứa tuổi) ở 30 và 40 dặm một giờ. Các chấm đặc là GIDAS (Đức, 1999 tới 2007, từ 15 tuổi trở lên) ở cùng các tốc độ ấy [@richards2010; @rosen2009]. Cả hai được vẽ lệch sang hai bên tốc độ một chút để không che các vạch.
:::

Quay lại hai chiếc xe của @ex:saf-sixty. Chiếc xe chạy $\qty{50}{km/h}$ dừng lại trước đứa trẻ. Chiếc xe chạy $\qty{60}{km/h}$ va vào đứa trẻ ở $\qty{44}{km/h}$, nơi đường cong cho nguy cơ khoảng $5\,\%$. Mẫu gộp mọi lứa tuổi. Nguy cơ còn phụ thuộc vào tuổi, vóc người và hình dạng đầu xe chứ không chỉ vào tốc độ. Nhưng chỉ thêm $\qty{10}{km/h}$ trên đồng hồ đã biến chuyện không va chạm gì thành một cú va với nguy cơ tử vong một phần hai mươi.

## Vì sao các đường cong cũ quá cao

Các nghiên cứu chuyên sâu tại hiện trường thường tới những vụ nặng nhất, còn hồ sơ cảnh sát chỉ thêm những vụ có người chết. Trong mẫu của Richards, 66 trên 197 người đi bộ đã chết, tức một phần ba. Trên đường sá nước Anh từ năm 2005 tới 2007, trong số người đi bộ bị thương do đầu ô tô đâm phải, $2{,}4\,\%$ đã chết. Vậy mỗi ca tử vong trong mẫu đại diện cho 5,26 ca tử vong trên đường, và mỗi người sống sót đại diện cho 109 người sống sót [@richards2010]. Richards gán các trọng số này cho mẫu trước khi khớp.

Nếu không có trọng số, cứ mỗi người sống sót mẫu sẽ chứa số ca tử vong nhiều gấp khoảng $109/5{,}26 = 21$ lần thực tế. Khi ấy đường khớp sẽ cho tỉ số chết trên sống lớn gấp khoảng 21 lần ở mọi tốc độ. Ở $\qty{48}{km/h}$, tỉ số $0{,}071/0{,}929 = 0{,}076$ sẽ thành $1{,}6$, tức nguy cơ $1{,}6/2{,}6 = 62\,\%$ thay vì $7\,\%$. Đây là lối lấy mẫu theo kết cục, và đó là lí do các đường cong cũ thổi phồng nguy cơ. Năm 1992 Pasanen khớp số liệu của Ashton và Mackay mà không dùng trọng số. Đường cong của ông được trích dẫn rộng rãi, chẳng hạn bởi Hội đồng An toàn Giao thông châu Âu năm 1995 và Tổ chức Y tế Thế giới năm 2004 [@richards2010]. Khi có trọng số theo cùng cách, số liệu của Ashton và Mackay cho $9\,\%$ ở $\qty{48}{km/h}$ và $50\,\%$ ở $\qty{64}{km/h}$. Phần giảm từ thập niên 1970 tới nay còn nhờ xe tốt hơn và chăm sóc y tế tốt hơn.

Ngay cả đường cong có trọng số cũng có thể hơi cao. Một số ca bị thương nhẹ và nặng không bao giờ được báo cho cảnh sát, nên số liệu toàn quốc dùng để đặt trọng số có quá ít người sống sót. Đường cong cũng là nguy cơ tử vong của một người đi bộ đã bị thương. Người bị xe đâm mà không bị thương thì không có mặt trong số liệu.

## Mô hình lũy thừa

Loại bằng chứng thứ hai đếm số người chết trên cả những con đường. Göran Nilsson đề xuất một quy tắc cho một con đường có tốc độ trung bình của dòng xe đổi từ $v_1$ sang $v_2$. Số người chết thay đổi theo một lũy thừa của tỉ số:
$$ \frac{N_2}{N_1} = \left( \frac{v_2}{v_1} \right)^{k} . $$ {#eq:saf-power}
Đây là một quy tắc đo được, không phải một định luật vật lí (math3:S18). Elvik khớp nó với 115 nghiên cứu gồm 526 ước tính, trên những con đường đã thay đổi tốc độ [@elvik2009]. Với số người chết, ông tìm được $k = 4{,}3$ trên mọi loại đường, với khoảng tin cậy $95\,\%$ từ 3,7 tới 4,9. Trên đường ngoài đô thị và đường tốc độ cao, $k = 4{,}6$, từ 4,0 tới 5,2. Trên đường đô thị và đường khu dân cư, $k = 3{,}0$, nhưng khoảng tin cậy trải từ $-0{,}5$ tới $6{,}5$, nên số liệu xác định nó rất kém.

Khi đó, giảm tốc độ trung bình đi $10\,\%$ cho $0{,}9^{4{,}3} = 0{,}64$ số người chết, tức ít hơn khoảng một phần ba, với khoảng tin cậy từ 0,60 tới 0,68. @fig:saf-power vẽ quy tắc này. Một lí do thô cho lũy thừa gần 4 là có hai thứ tăng theo bình phương của tốc độ. Quãng đường dừng của @sec:saf-stopping, và cùng với nó là khả năng một mối nguy đến quá muộn để tránh, tăng gần như $v^2$. Năng lượng của mỗi vụ va chạm tăng như $v^2$. Tích của chúng tăng như $v^4$. Đây là một lập luận gợi ý, không phải một phép suy ra, và $k$ đo được không nhất thiết bằng 4.

::: figure fig:saf-power {fig=b1-12-power width=0.8}
Số người chết trên một con đường theo sự thay đổi tốc độ trung bình của nó, cả hai đều tính bằng tỉ số so với giá trị trước, theo @eq:saf-power. Đường liền nét là $k = 4{,}3$ cho mọi loại đường, và dải tô màu là khoảng tin cậy $95\,\%$ của nó, từ 3,7 tới 4,9 [@elvik2009]. Đường nét đứt là $k = 3{,}0$ cho đường đô thị và đường khu dân cư, với khoảng tin cậy rộng hơn cả hình vẽ.
:::

Elvik lưu ý rằng một lũy thừa duy nhất không khớp với mọi con đường. Cùng một thay đổi tương đối của tốc độ có tác dụng nhỏ hơn khi tốc độ thấp, dưới khoảng $\qty{60}{km/h}$, so với khi tốc độ cao. Các số mũ cũng nhỏ dần qua các năm [@elvik2009]. Vì vậy quy tắc này tốt để ước lượng độ lớn của một tác dụng trên đường nhanh, và kém hơn trên một con phố chậm. Ở đó đường cong nguy cơ của người đi bộ cho biết nhiều hơn.

::: check chk:saf-risk
1. Theo @eq:saf-risk, tìm nguy cơ tử vong của một người đi bộ bị đâm ở $\qty{40}{km/h}$.
2. Tốc độ trung bình trên một con đường ngoài đô thị giảm từ 90 xuống $\qty{81}{km/h}$. Theo @eq:saf-power với $k = 4{,}6$, số người chết giảm đi bao nhiêu phần?
3. Một nghiên cứu chỉ tới những vụ va chạm có người chết hoặc bị thương nặng. Vì sao một đường cong khớp với nó mà không có trọng số lại thổi phồng nguy cơ?
:::
