---
title: Va chạm
source: content/M1-mechanics/07-collisions/index.md
source_hash: "8ce25efc"
translator: agent:m1ch07
reviewed_by: ""
---

::: figure fig:opening-bounce-sound {fig=m1-07-opening-bounce-sound width=1}
(a) Âm thanh của một quả bóng nảy trên sàn cứng, do một điện thoại ghi lại. Mỗi lần nảy tạo ra một tiếng gõ. Các tiếng gõ đến ngày càng sát nhau và dừng lại sau khoảng \qty{4}{s}. (b) Khoảng thời gian giữa một tiếng gõ và tiếng gõ tiếp theo, theo số thứ tự của lần nảy. Mỗi khoảng thời gian bằng cùng một phần, 0,85, của khoảng thời gian trước nó, nên các khoảng thời gian lập thành một cấp số nhân. Trục đứng có thang logarit, nên các điểm nằm trên một đường thẳng. Bản ghi được tính từ mô hình một quả bóng có $e = 0{,}85$ thả từ độ cao \qty{0.50}{m}; bài thí nghiệm của chương này cho bạn một bản ghi của chính bạn.
:::

Hãy thả một quả bóng xuống sàn cứng và lắng nghe. Quả bóng nảy lên với một tiếng gõ, bay lên, rơi xuống và lại gõ một tiếng. Mỗi lần nảy thấp hơn lần trước, và các tiếng gõ đến ngày càng nhanh, như một hồi trống mỗi lúc một dồn dập. Sau vài giây, quả bóng nằm yên. Một điện thoại có ứng dụng phyphox ghi lại các tiếng gõ và cho thời điểm của từng tiếng, như trên @fig:opening-bounce-sound.

Các khoảng thời gian giữa các tiếng gõ tuân theo một quy luật đơn giản. Mỗi khoảng thời gian bằng cùng một phần của khoảng thời gian trước nó. Với quả bóng trong hình, phần đó là 0,85, ở lần nảy thứ nhất cũng như ở lần nảy thứ mười. Quả bóng không mất cùng một lượng tốc độ sau mỗi lần nảy. Nó giữ lại cùng một tỉ lệ của tốc độ. Trong mô hình đơn giản nhất, nó thậm chí nảy vô số lần, vậy mà vẫn nằm yên sau vài giây. Ta sẽ thấy vì sao có thể như vậy. Nhưng phần năng lượng mà quả bóng mất sau mỗi lần nảy đi đâu?

Một lần nảy là một va chạm của quả bóng với sàn. Ở Chương 5, bạn đã thấy rằng động lượng toàn phần của hai vật như nhau trước và sau va chạm. Đó là một quy luật. Một quy luật thì chưa đủ, vì sau va chạm trên một đường thẳng có hai tốc độ chưa biết. Quy luật thứ hai liên quan đến năng lượng. Trong một số va chạm, động năng như nhau trước và sau va chạm. Trong phần lớn các va chạm thì không, và phần động năng mất đi trở thành âm thanh, dao động và nội năng của các vật. Chương này đo phần mất mát đó bằng một con số, hệ số phục hồi, và tìm mất mát lớn nhất mà định luật bảo toàn động lượng cho phép. Một hệ quy chiếu chuyển động cùng khối tâm làm cho mỗi va chạm trở nên đơn giản. Cũng những ý tưởng đó giải thích trợ lực hấp dẫn của một tàu thăm dò vũ trụ, và cú đẩy mà tàu vũ trụ DART truyền cho một tiểu hành tinh năm 2022.

## Mục tiêu

Sau chương này, bạn có thể:

- giải các bài toán va chạm đàn hồi và va chạm không đàn hồi trong một chiều, và trong hai chiều với sự trợ giúp của một hình vẽ;
- tìm hệ số phục hồi của một quả bóng từ các khoảng thời gian giữa các lần nảy của nó, với sai số 1 phần trăm;
- dùng hệ quy chiếu khối tâm và khối lượng rút gọn để tìm phần năng lượng mà một va chạm có thể biến thành các dạng khác;
- tìm góc giữa đường đi của hai quả bóng giống nhau sau một va chạm đàn hồi, và góc tán xạ theo tham số va chạm;
- giải thích trợ lực hấp dẫn như một va chạm đàn hồi với một hành tinh, và tìm cú đẩy của vụ va chạm DART từ số liệu đo được.

## Bạn đã sẵn sàng chưa?

Chương này dùng động lượng của Chương 5, động năng của Chương 6, phép đổi hệ quy chiếu của Chương 2 và cấp số nhân của Math 3.0. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc lại phần được nêu sau câu hỏi.

::: check chk:collisions-ready
1. Một quả bóng \qty{0.50}{kg} chuyển động với tốc độ \qty{4.0}{m/s} sang phải, và một quả bóng \qty{1.5}{kg} chuyển động với tốc độ \qty{1.0}{m/s} sang trái. Động lượng toàn phần của chúng bằng bao nhiêu? (Chương 5, @sec:conservation-of-momentum)
2. Động năng của quả bóng thứ nhất bằng bao nhiêu? Hãy viết động năng theo động lượng $p$ thay cho tốc độ. (Chương 6, @sec:kinetic-energy)
3. Một đoàn tàu chạy với tốc độ \qty{20}{m/s}. Một hành khách đi về phía đầu tàu với tốc độ \qty{1.5}{m/s} so với tàu. Hành khách chuyển động nhanh bao nhiêu so với mặt đất? (Chương 2, chuyển động tương đối)
4. Tính tổng $1 + 0{,}8 + 0{,}8^2 + 0{,}8^3 + \dots$ (math3:N1, Chương 4, cấp số nhân)
5. Một quả bóng rơi từ trạng thái nghỉ qua độ cao \qty{1.25}{m}. Nó chạm sàn với tốc độ bao nhiêu? Lấy $g = \const{g}$. (Chương 1, rơi tự do, hoặc Chương 6, @sec:conservation-of-energy)
:::

## Dự đoán

Một quả bi-a lăn về phía một quả bi thứ hai cùng khối lượng đang đứng yên. Nó không va trực diện mà lệch sang một bên một chút, như @fig:predict-billiards cho thấy. Sau va chạm, cả hai quả bi đều chuyển động. Bỏ qua sự quay của các quả bi và ma sát của mặt nỉ trong thời gian tiếp xúc ngắn.

::: figure fig:predict-billiards {fig=m1-07-predict-billiards width=0.8}
Một quả bi-a đang chuyển động va vào một quả bi cùng khối lượng đang đứng yên, hơi lệch tâm. Hai quả bi rời đi theo hai đường. Góc giữa hai đường đó bằng bao nhiêu?
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. Góc giữa hai đường đi nhỏ hơn, bằng hay lớn hơn $90^\circ$? Góc đó có phụ thuộc vào việc quả bi thứ nhất va lệch tâm bao nhiêu không? @sec:collisions-in-2d trả lời cả hai câu hỏi bằng một lập luận ngắn về năng lượng và động lượng.
