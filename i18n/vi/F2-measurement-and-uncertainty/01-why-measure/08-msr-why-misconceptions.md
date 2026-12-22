---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/01-why-measure/08-msr-why-misconceptions.md
source_hash: "1f4ea844"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về phép đo là phổ biến, ở sinh viên và trên báo chí. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó từ chương này.

::: misconception mis:msr-no-uncertainty (Một phép đo tốt không có độ bất định)
Mọi phép đo đều có một độ bất định, và một phép đo tốt nêu rõ nó. Các phép đo tốt nhất của hằng số Planck trước năm 2019 có độ bất định chuẩn tương đối khoảng $1 \times 10^{-8}$, không phải bằng không (@ex:msr-h-values). Những con số không có độ bất định chỉ thuộc hai loại: các số được cố định bằng một định nghĩa, như bảy hằng số xác định của SI (@sec:msr-si), và các số đếm những vật riêng rẽ, như 20 đồng xu. Điều làm cho một phép đo tốt không phải là một độ bất định nhỏ mà là một độ bất định trung thực: một độ bất định được nêu ra bao được các sai số còn lại (@sec:msr-error-uncertainty).
:::

::: misconception mis:msr-digits-accuracy (Màn hiển thị có nhiều chữ số hơn nghĩa là số đọc chính xác hơn)
Một màn hiển thị cho thấy độ phân giải của nó, không phải độ chính xác của nó. Một cái cân đọc đến 0,1 g có thể đọc cao hơn 0,6 phần trăm, tức là 3 g ở 500 g. Khi đó một cái cân đọc đến 1 g và đã được kiểm tra đến 0,5 g lại gần giá trị thực hơn (@fig:msr-misc-digits). Các chữ số mà một màn hiển thị cho thấy nói nó chia thang đo của chính nó mịn đến đâu. Giá trị của nó gần giá trị thực đến đâu thì đến từ một phép kiểm tra với một chuẩn tham chiếu (@lab:msr-scale-check), và chỉ phép kiểm tra đó cho độ bất định.
:::

::: figure fig:msr-misc-digits {fig=f2-01-misc-digits width=0.9}
Hai cái cân và một khối lượng 500,0 g. Cân A chỉ 503,0 g với một chữ số thập phân; nó đọc cao hơn 0,6 phần trăm. Cân B chỉ 500 g, không có chữ số thập phân; nó đã được kiểm tra đến 0,5 g. Trên trục khối lượng bên dưới, A có một thanh hẹp bằng độ phân giải của nó, nằm xa 500,0 g, còn B có một thanh rộng hơn bằng phép kiểm tra của nó, bao được 500,0 g.
:::

::: misconception mis:msr-error-uncertainty-same (Sai số và độ bất định là hai từ cho cùng một thứ)
Sai số của một phép đo là giá trị đo được trừ giá trị thực: một con số có dấu mà bạn không bao giờ biết (@sec:msr-error-uncertainty). Độ bất định là một độ rộng được nêu ra, không có dấu, mà bạn tìm từ những gì bạn biết về phép đo (@fig:msr-error-target). Một kết quả có thể mang một độ bất định và không thể mang một sai số. Một độ bất định nhỏ cũng không hứa hẹn một sai số nhỏ: tám giá trị của $h$ trong @fig:msr-planck-values đều có độ bất định nhỏ. Một số giá trị trong đó hẳn đã có sai số lớn hơn độ bất định của chúng, vì chúng khác nhau nhiều hơn mức các độ bất định cho phép.
:::

::: misconception mis:msr-paris-objects (Các đơn vị SI được định nghĩa bằng các vật lưu giữ ở Paris)
Điều đó đúng với kilôgam cho đến năm 2019, và với mét cho đến năm 1960. Từ ngày 20 tháng 5 năm 2019, mọi đơn vị của SI được định nghĩa bằng cách cố định giá trị của bảy hằng số tự nhiên và hằng số quy ước (@sec:msr-si). Mẫu chuẩn cũ của kilôgam vẫn được lưu giữ gần Paris, và khối lượng của nó nay là một đại lượng đo được, có độ bất định (@sec:msr-kilogram). Bất kì phòng thí nghiệm nào có một cân Kibble hoặc một quả cầu silicon đều có thể thực hiện kilôgam mà không cần đến Paris.
:::

::: misconception mis:msr-calibrated-exact (Một dụng cụ đã hiệu chuẩn là chính xác tuyệt đối)
Một phép hiệu chuẩn so sánh một dụng cụ với một chuẩn tham chiếu tốt hơn, và nêu một số hiệu chính cùng độ bất định của nó. Độ bất định của phép hiệu chuẩn ở lại trong mọi số đọc về sau, và nó tăng lên ở mỗi bậc của chuỗi (@fig:msr-traceability-ladder). Một dụng cụ cũng bị trôi sau khi hiệu chuẩn, vì thế các giấy chứng nhận có ghi ngày và các phòng thí nghiệm hiệu chuẩn lại. Trong @lab:msr-scale-check, cái cân được kiểm tra với các đồng xu, và phép kiểm tra để lại một độ bất định chuẩn 0,6 g ở 100 g. Cái cân vẫn có thể lệch 0,6 g, và phép kiểm tra không thể cho biết.
:::

::: misconception mis:msr-differ-conflict (Hai kết quả khác nhau là mâu thuẫn với nhau)
Hai kết quả của cùng một đại lượng đo hầu như luôn khác nhau, vì mỗi kết quả có sai số riêng. Chúng chỉ mâu thuẫn khi hiệu của chúng lớn so với độ bất định chuẩn của hiệu đó (@eq:msr-compatible trong @sec:msr-measurement). Ba cái cân ở phần mở đầu khác nhau tới 6 g mà vẫn phù hợp, vì hiệu 6 g chỉ bằng 1,4 lần độ bất định chuẩn của nó (@ex:msr-three-scales). Hai độ dài của bàn trong @ex:msr-two-desks chỉ khác nhau 2 mm mà không phù hợp, vì hiệu của chúng bằng 2,4 lần độ bất định chuẩn của nó. Riêng một hiệu thì không nói lên điều gì; hiệu chia cho độ bất định của nó mới nói lên điều gì đó.
:::
