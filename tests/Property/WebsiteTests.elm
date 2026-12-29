module Property.WebsiteTests exposing (suite)

import Expect
import Html
import Test exposing (Test, describe, test)
import Test.Html.Query as Query
import Test.Html.Selector exposing (tag, text)
import Website


suite : Test
suite =
    describe "Preserved public website"
        [ test "keeps human-led positioning and no-funding-guarantee boundaries" <|
            \_ ->
                Website.view ()
                    |> .body
                    |> Html.div []
                    |> Query.fromHtml
                    |> Query.has
                        [ text "Morne Olivier leads Synthesis Frame."
                        , text "We do not make funding decisions"
                        , text "Target: within 2–3 working days"
                        ]
        , test "contains no client intake or login form" <|
            \_ ->
                Website.view ()
                    |> .body
                    |> Html.div []
                    |> Query.fromHtml
                    |> Query.hasNot [ tag "form" ]
        , test "keeps public page title" <|
            \_ ->
                Expect.equal "Synthesis Frame | Pre-VDR Readiness" (Website.view ()).title
        ]
