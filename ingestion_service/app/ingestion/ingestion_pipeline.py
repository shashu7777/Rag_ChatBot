from llama_index.core.ingestion import IngestionPipeline
from llama_index.core.node_parser import SentenceSplitter
from ingestion_service.app.embedding.embedding_factory import EmbeddingFactory

class DocumentIngestionPipeline:

    def __init__(self):
        
        self.embedding_model = (
            EmbeddingFactory.create_embedding_model()
        )

        self.pipeline = IngestionPipeline(

            transformations=[

                SentenceSplitter(
                    chunk_size=512,
                    chunk_overlap=50
                ),
                self.embedding_model

            ]

        )

    def process_documents(self, documents):

        nodes = self.pipeline.run(
            documents=documents
        )
        
        for i, node in enumerate(nodes):
                print(f"--- Chunk {i+1} ---")
                print(f"Length: {len(node.text)} chars")
                print(f"Text: {node.text}")  
                print(f"Metadata: {node.metadata}")
                print()
                
                
        for i, node in enumerate(nodes):

                print(f"--- Node {i+1} ---")

                print("Node ID:", node.node_id)
                print("Text:", node.text)

                print("Relationships:")
                for relationship, related_nodes in node.relationships.items():

                    print("Relationship:", relationship)

                    if isinstance(related_nodes, list):
                        for related_node in related_nodes:
                            print("Related Node ID:", related_node.node_id)
                    else:
                        print("Related Node ID:", related_nodes.node_id)        

        return nodes