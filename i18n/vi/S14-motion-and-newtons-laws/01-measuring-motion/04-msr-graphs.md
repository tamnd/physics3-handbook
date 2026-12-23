---
title: Dữ liệu trên đồ thị
source: content/S14-motion-and-newtons-laws/01-measuring-motion/04-msr-graphs.md
source_hash: "c6f02afd"
translator: agent
reviewed_by: ""
---

Một bảng số che giấu quy luật của nó, còn một đồ thị cho thấy quy luật đó ngay lập tức. Cuốn sách này vẽ mọi bộ dữ liệu thành một đồ thị, mỗi lần theo cùng các quy tắc.

## Trục, thang chia và thanh sai số

Hãy đặt đại lượng mà bạn chọn, thường là thời gian, trên trục nằm ngang, và đại lượng mà bạn đo trên trục thẳng đứng. Hãy viết tên hoặc kí hiệu của mỗi đại lượng ở trục của nó, với đơn vị trong ngoặc, như $t$ (s). Hãy chọn một thang chia có các bước 1, 2 hoặc 5 nhân một lũy thừa của 10, để bạn đọc các điểm dễ dàng, và để dữ liệu lấp gần hết đồ thị.

Mỗi điểm đo có một độ bất định. Hãy vẽ nó thành một *thanh sai số*: một đoạn thẳng ngắn từ giá trị trừ độ bất định đến giá trị cộng độ bất định. Một điểm có thanh dài thì kém chắc chắn hơn một điểm có thanh ngắn. Một đường thẳng qua dữ liệu phù hợp với một điểm nếu nó đi qua thanh sai số của điểm đó.

## Một đường thẳng qua các điểm

Một chiếc ô tô đồ chơi lăn trên sàn, và một người bạn đánh dấu vị trí của nó mỗi giây bằng phấn. Vị trí $x$ được đo từ vạch xuất phát bằng một thước dây, tới \qty{0.05}{m}. @fig:msr-car-line cho thấy bốn điểm với các thanh sai số của chúng. Chúng nằm gần một đường thẳng.

::: figure fig:msr-car-line {fig=s14-01-car-line width=0.9}
Vị trí của một chiếc ô tô đồ chơi theo thời gian, đo mỗi giây (số đọc giả định cho ví dụ này). Các thanh sai số cho thấy độ bất định \qty{0.05}{m}. Đường thẳng đi qua cả bốn thanh sai số. Hai điểm rỗng trên đường thẳng, ở \qty{0.5}{s} và \qty{4.5}{s}, được dùng để tìm độ dốc.
:::

Hãy vẽ đường thẳng bằng một cái thước sao cho nó đi qua nhiều thanh sai số nhất có thể, với số điểm ở trên nó gần bằng số điểm ở dưới. Đây là một đường thẳng *vẽ bằng mắt*. Một bảng tính hoặc một máy tính vẽ đồ thị có thể vẽ đường thẳng giúp bạn: nó được gọi là một *đường xu hướng*, và nó cho độ dốc và tung độ gốc dưới dạng số. Hai cách cho gần như cùng một đường thẳng khi dữ liệu tốt.

Độ dốc của một đường thẳng là độ tăng của nó chia cho khoảng ngang của nó. Trên một đồ thị vị trí theo thời gian, độ tăng là một quãng đường và khoảng ngang là một thời gian, nên độ dốc là quãng đường trong mỗi đơn vị thời gian: một tốc độ. Độ dốc của một đồ thị là một tốc độ biến đổi, tức là độ thay đổi của đại lượng thẳng đứng cho mỗi đơn vị của đại lượng nằm ngang. Chương 2 dùng ý này cho vận tốc, và Chương 3 dùng nó cho gia tốc.

::: example ex:msr-slope (Độ dốc qua bốn điểm)
Hãy tìm tốc độ của chiếc ô tô đồ chơi ở @fig:msr-car-line từ độ dốc của đường thẳng.

Hãy lấy hai điểm trên đường thẳng, không phải hai điểm dữ liệu, và lấy chúng cách xa nhau. Đường thẳng đi qua \qty{0.30}{m} ở \qty{0.5}{s} và qua \qty{2.30}{m} ở \qty{4.5}{s}. Độ tăng là $\qty{2.30}{m} - \qty{0.30}{m} = \qty{2.00}{m}$, và khoảng ngang là $\qty{4.5}{s} - \qty{0.5}{s} = \qty{4.0}{s}$. Vậy độ dốc là
$$ \frac{\qty{2.00}{m}}{\qty{4.0}{s}} = \qty{0.50}{m/s}. $$
Chiếc xe chuyển động với tốc độ khoảng \qty{0.50}{m/s}. Một đường xu hướng qua bốn điểm cho độ dốc \qty{0.500}{m/s}, phù hợp với kết quả trên.

Kiểm tra: trong mỗi giây của dữ liệu, chiếc xe đi được khoảng nửa mét, từ \qty{0.55}{m} đến \qty{1.02}{m}, đến \qty{1.58}{m} và đến \qty{2.03}{m}. Đường thẳng không đi qua gốc tọa độ: ở $t = 0$ nó ở khoảng \qty{0.05}{m}. Đây là độ lớn của một thanh sai số, nên chiếc xe có thể đã ở trên vạch xuất phát lúc $t = 0$.
:::

## Điểm nằm lệch

Đôi khi một điểm nằm xa đường thẳng đi qua các điểm còn lại. Ở @fig:msr-outlier, điểm ở \qty{3.0}{s} nằm trên đường thẳng \qty{0.3}{m}, gấp sáu lần thanh sai số của nó. Đã có điều gì đó sai với điểm này: vết phấn ở sai chỗ, hoặc thước dây bị đọc sai.

::: figure fig:msr-outlier {fig=s14-01-outlier width=0.9}
Một lần chạy thứ hai của chiếc ô tô đồ chơi ở @fig:msr-car-line (số đọc giả định). Điểm ở \qty{3.0}{s} nằm cao hơn hẳn đường thẳng qua ba điểm kia. Điểm rỗng là vị trí đo lại từ một vết phấn mới, và nó nằm trên đường thẳng.
:::

Đừng xóa một điểm vì nó không khớp. Trước hết hãy tìm nguyên nhân, và nếu có thể, hãy đo lại. Ở @fig:msr-outlier, một vết phấn mới ở \qty{3.0}{s} cho một điểm nằm trên đường thẳng. Khi đó bạn có thể bỏ điểm cũ, và nói trong báo cáo rằng bạn đã bỏ nó và vì sao. Một điểm lệch khỏi đường thẳng mà bạn không tìm được lí do thì vẫn ở lại trên đồ thị. Nó có thể là dấu hiệu đầu tiên của một điều mới.

## Một cuộc đua trên đồ thị

@fig:msr-bolt-splits cho thấy dữ liệu thật, vị trí của Bolt theo thời gian trong trận chung kết ở Berlin [@graubner2011]. Các thiết bị laser đo thời gian ở mỗi mốc 10 m, với độ bất định \qty{0.02}{s}. Điểm đầu tiên ở thời gian phản xạ, \qty{0.146}{s} sau tiếng súng, khi Bolt rời bàn đạp.

::: figure fig:msr-bolt-splits {fig=s14-01-bolt-splits width=0.9}
Vị trí của Usain Bolt theo thời gian tính từ tiếng súng trong trận chung kết 100 m ở Berlin năm 2009, từ các thời gian chặng 10 m của Graubner và Nixdorf (2011). Điểm đầu tiên là cú đạp rời bàn đạp, ở thời gian phản xạ. Các thanh sai số \qty{0.02}{s} nhỏ hơn các chấm. Hai độ dốc cho tốc độ trung bình từ 0 đến 10 m và từ 60 đến 80 m.
:::

Đồ thị cong ở đoạn đầu, nơi Bolt tăng tốc, và gần như thẳng sau khoảng 50 m. Độ dốc của nó cho tốc độ trung bình giữa hai mốc. Từ vạch xuất phát đến 10 m, độ dốc là $\qty{10}{m} / (\qty{1.88}{s} - \qty{0.146}{s}) = \qty{5.77}{m/s}$. Từ 60 m đến 80 m, nó là $\qty{20}{m} / (\qty{7.92}{s} - \qty{6.29}{s}) = \qty{12.27}{m/s}$, lớn hơn hai lần. Chương 2 đọc kĩ các đồ thị loại này.

::: check chk:msr-graphs
1. Độ dốc của một đồ thị vị trí theo thời gian là gì, và đơn vị của nó là gì nếu vị trí tính bằng mét và thời gian tính bằng giây?
2. Một đường thẳng đi qua \qty{1.0}{m} ở \qty{2.0}{s} và qua \qty{4.0}{m} ở \qty{8.0}{s}. Hãy tìm độ dốc của nó.
3. Một điểm nằm xa đường thẳng qua các điểm còn lại. Bạn làm gì trước tiên?
:::
